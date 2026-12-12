# Sorting Algorithm Visualizer
#Ben Aloia

import random

import gradio as gr
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

#  Reading the user input

def parse_numbers(text):
    text = text.replace(",", " ")
    pieces = text.split()
    if len(pieces) == 0:
        return [], "Please enter some numbers, or click Random list."
    numbers = []
    for piece in pieces:
        try:
            numbers.append(int(piece))
        except ValueError:
            return [], "'" + piece + "' is not a whole number. Use numbers like 5, 3, 8."
    if len(numbers) < 2:
        return [], "Please enter at least 2 numbers."
    if len(numbers) > 20:
        return [], "Please enter at most 20 numbers so the chart stays readable."
    return numbers, ""

def make_step(numbers, highlight, message):
    return {"numbers": numbers.copy(), "highlight": highlight, "message": message}

def bubble_sort_steps(numbers):
    nums = numbers.copy()
    steps = [make_step(nums, [], "Starting list.")]
    comparisons = 0
    swaps = 0
    n = len(nums)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            comparisons += 1
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swaps += 1
                swapped = True
                steps.append(make_step(nums, [j, j + 1],
                    "Compare " + str(nums[j + 1]) + " and " + str(nums[j]) + ": out of order, so swap them."))
            else:
                steps.append(make_step(nums, [j, j + 1],
                    "Compare " + str(nums[j]) + " and " + str(nums[j + 1]) + ": already in order."))
        if not swapped:
            break
    steps.append(make_step(nums, [], "Done! The list is sorted."))
    return steps, comparisons, swaps

def selection_sort_steps(numbers):
    nums = numbers.copy()
    steps = [make_step(nums, [], "Starting list.")]
    comparisons = 0
    swaps = 0
    n = len(nums)
    for i in range(n - 1):
        smallest = i
        for j in range(i + 1, n):
            comparisons += 1
            if nums[j] < nums[smallest]:
                message = (str(nums[j]) + " is smaller than " + str(nums[smallest]) +
                           ", so it is the new smallest.")
                smallest = j
            else:
                message = (str(nums[j]) + " is not smaller than " + str(nums[smallest]) +
                           ". Smallest is still " + str(nums[smallest]) + ".")
            steps.append(make_step(nums, [smallest, j], message))
        if smallest != i:
            nums[i], nums[smallest] = nums[smallest], nums[i]
            swaps += 1
        steps.append(make_step(nums, [i, smallest],
            "Put the smallest number, " + str(nums[i]) + ", at position " + str(i) + "."))
    steps.append(make_step(nums, [], "Done! The list is sorted."))
    return steps, comparisons, swaps
def insertion_sort_steps(numbers):
    nums = numbers.copy()
    steps = [make_step(nums, [], "Starting list.")]
    comparisons = 0
    swaps = 0
    for i in range(1, len(nums)):
        j = i

        while j > 0:
            comparisons += 1
            if nums[j - 1] > nums[j]:
                nums[j - 1], nums[j] = nums[j], nums[j - 1]
                swaps += 1
                steps.append(make_step(nums, [j - 1, j],
                    str(nums[j - 1]) + " is smaller than " + str(nums[j]) + ", so it moves left."))
                j -= 1
            else:
                steps.append(make_step(nums, [j - 1, j],
                    str(nums[j]) + " is in the right place."))
                break
    steps.append(make_step(nums, [], "Done! The list is sorted."))
    return steps, comparisons, swaps


ALGORITHMS = {
    "Bubble Sort": bubble_sort_steps,
    "Selection Sort": selection_sort_steps,
    "Insertion Sort": insertion_sort_steps,
}

DESCRIPTIONS = {
    "Bubble Sort": "Compares neighbours and swaps them if they are out of order. "
                   "After each pass, the biggest remaining number has 'bubbled' to the end.",
    "Selection Sort": "Finds the smallest remaining number and puts it at the front, "
                      "one position at a time.",
    "Insertion Sort": "Takes each number in turn and slides it left until it sits "
                      "in the right place, like sorting cards in your hand.",
}

#Drawing the chart

def make_chart(step):
    """Draw one step as a bar chart. Highlighted bars are orange."""
    numbers = step["numbers"]
    colors = []
    for i in range(len(numbers)):
        if step["message"].startswith("Done"):
            colors.append("mediumseagreen")
        elif i in step["highlight"]:
            colors.append("orange")
        else:
            colors.append("steelblue")
    fig, ax = plt.subplots(figsize=(8, 4))
    positions = list(range(len(numbers)))
    ax.bar(positions, numbers, color=colors)
    for i in range(len(numbers)):
        ax.text(i, numbers[i], str(numbers[i]), ha="center", va="bottom")
    ax.set_xticks(positions)
    ax.set_xlabel("Position in the list")
    ax.set_ylabel("Value")
    ax.axhline(0, color="gray", linewidth=0.8)
    ax.set_ylim(min(0, min(numbers)) * 1.15, max(1, max(numbers)) * 1.15)
    fig.tight_layout()
    plt.close(fig)
    return fig

#Conecting Buttons

def random_list():
    numbers = []
    for _ in range(10):
        numbers.append(random.randint(1, 50))
    return ", ".join(str(x) for x in numbers)


def run_sort(text, algorithm):
    """Called by the Sort button. Records every step and shows the first one."""
    numbers, error = parse_numbers(text)
    if error != "":
        return None, gr.Slider(minimum=0, maximum=1, value=0, step=1), error, "", []
    steps, comparisons, swaps = ALGORITHMS[algorithm](numbers)
    stats = (algorithm + " sorted " + str(len(numbers)) + " numbers using " +
             str(comparisons) + " comparisons and " + str(swaps) + " swaps.")
    slider = gr.Slider(minimum=0, maximum=len(steps) - 1, value=0, step=1)
    return make_chart(steps[0]), slider, "Step 0: " + steps[0]["message"], stats, steps


def show_step(step_number, steps):
    if len(steps) == 0:
        return None, "Click Sort first."
    step_number = int(step_number)
    if step_number >= len(steps):
        step_number = len(steps) - 1
    step = steps[step_number]
    return make_chart(step), "Step " + str(step_number) + ": " + step["message"]


def next_step(step_number, steps):
    if len(steps) == 0:
        return 0
    return min(int(step_number) + 1, len(steps) - 1)


def previous_step(step_number, steps):
    return max(int(step_number) - 1, 0)


def compare_all(text):
    numbers, error = parse_numbers(text)
    if error != "":
        return error
    table = "| Algorithm | Comparisons | Swaps |\n| --- | --- | --- |\n"
    for name in ALGORITHMS:
        steps, comparisons, swaps = ALGORITHMS[name](numbers)
        table += "| " + name + " | " + str(comparisons) + " | " + str(swaps) + " |\n"
    return table


def show_description(algorithm):
    return DESCRIPTIONS[algorithm]

with gr.Blocks(title="Sorting Algorithm Visualizer") as demo:
        gr.Markdown("# Sorting Algorithm Visualizer\n"
                "Enter some numbers, choose an algorithm, and watch it sort step by step.")

        steps_state = gr.State([])

        with gr.Row():
            numbers_box = gr.Textbox(label="Numbers (separated by commas)", value="29, 10, 14, 37, 13, 5")
            random_button = gr.Button("Random list")
        algorithm_box = gr.Dropdown(list(ALGORITHMS), value="Bubble Sort", label="Algorithm")
        description_box = gr.Markdown(DESCRIPTIONS["Bubble Sort"])
        sort_button = gr.Button("Sort", variant="primary")

        chart = gr.Plot(label="Chart")
        message_box = gr.Textbox(label="What is happening", interactive=False)
        step_slider = gr.Slider(minimum=0, maximum=1, value=0, step=1, label="Step")
        with gr.Row():
            previous_button = gr.Button("Previous step")
            next_button = gr.Button("Next step")
        stats_box = gr.Textbox(label="Statistics", interactive=False)

        compare_button = gr.Button("Compare all 3 algorithms on this list")
        compare_box = gr.Markdown()

    # connect the buttons to the functions
        random_button.click(fn=random_list, inputs=None, outputs=numbers_box)
        algorithm_box.change(fn=show_description, inputs=algorithm_box, outputs=description_box)
        sort_button.click(fn=run_sort, inputs=[numbers_box, algorithm_box],
                      outputs=[chart, step_slider, message_box, stats_box, steps_state])
        step_slider.change(fn=show_step, inputs=[step_slider, steps_state],
                       outputs=[chart, message_box])
        next_button.click(fn=next_step, inputs=[step_slider, steps_state], outputs=step_slider)
        previous_button.click(fn=previous_step, inputs=[step_slider, steps_state], outputs=step_slider)
        compare_button.click(fn=compare_all, inputs=numbers_box, outputs=compare_box)






if __name__ == "__main__":
    demo.launch()


