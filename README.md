Sorting Visualizer
CISC-121 | Queen's University

🎬 Demo Video



https://github.com/user-attachments/assets/19d01b62-b55e-447c-8c3e-cc5cb47859cf






Watch the Project Demonstration


🌐 Live Application 
Launch the Application


Project Description
Sorting Algorithm Visualizer is a python app that shows how bubble sort, selection sort, and insertion sort work, one comparison at a time.  You can type a list of number, or have one generated for you, then you chose an algorithm, and step through the sort on a bar chart.  Each step contains a sentence that explains what just happened as well.

The sorting algorithms are hard to picture just by reading the code, since everything takes place inside of nested loops.  The app is for students just learning sorting for the first time, it shows every comparison and swap, and counts how much work each algorithm does, so you can see why some algorithms are more efficient/faster then another.


Screenshots 
Figure 1: Main application interface.
<img width="802" height="901" alt="image" src="https://github.com/user-attachments/assets/e5048771-7f2f-4ece-bc1d-24ca74db801f" />
<img width="832" height="775" alt="image" src="https://github.com/user-attachments/assets/fe8a221b-dd1a-403b-8116-d6dca8ae408f" />


interface
Figure 2: 
<img width="852" height="892" alt="image" src="https://github.com/user-attachments/assets/bf8fe68e-c47e-4a83-825c-d6c0eaef37a1" />
<img width="830" height="545" alt="image" src="https://github.com/user-attachments/assets/22f52ec7-0d83-48d2-8fbd-8491df48dae6" />


Features
- Type your own list of 2 - 20 whole numbers, or click on random list to get 10 numbers
- chose one of the three algorithms from the drop down, it also contains a short explanation of each
- Watch the sort on a bar chart, the two numbers being compared or swapped will turn orange, and every bar turns green when the list is properly sorted
- Step through the sort with a slider or the previous step and next step buttons 
-  Read a message for every step, for example "compare 20 and 10: out of order, so swap them"
-  see how many comparisons and swaps the sort needed
-  click compare all 3 algorithms to see a table of comparisons and swaps for each algorithm on the same list.
-  Get a clear error message instead of a crash for empty input, letters decimals or too few or too many numbers


Technologies Used
Python
Gradio
Pillow
Matplotlib

Installation and Running the Application
Prerequisites
Python 
Gardio
Matplotlib
Pycharm

Required Python libraries
Step 1: Clone the repository
git clone YOUR_GITHUB_REPOSITORY_LINK

Step 2: Install dependencies
pip install -r requirements.txt

Step 3: Run the application
python app.py
Open the link it prints out
python test_app.py 
it prints All tests passed! if everything works

How the code works
- parse_numbers turns the text box into a list of whole numbers, or returns an error message if the input is invalid
- bubble_sort_steps, slection_sort_steps and insertion_sort_steps sort a copy of the list.  Every time they compare or swap, they save a "step".  A dictionary holding the list at that moment, which bars to highlight, and a message.  They also count comparisons and swaps.
- make_chart draws one step as a bar chart using the Matplotlib
- The interface is built with gr.Blocks. Each button is connected to a function with .click(). The steps are kept in a gr.State, so the slider can jump to any step without sorting again

Lessons Learned
While I was building this project a lot of things came up.  First of all this is by far the largest project we have done is this course, it puts together a lot of concepts we have learned, but especially building a graphical interface using Gradio.  This has not come up in one of our assignments yet, so it by far had the largest learning curve.  Connecting python functions to a graphical interface, each of the buttons run a function, and they return values back to other components of the function.  A big part of this learning curve was also the necessity of gr.state, as the app needs to remember the list of sort steps between clicks, so the slider and the next and previous buttons can show any step without sorting again.    

Some examples of errors i learned where, Name error because insertion_sort_steps was used in algorithms dictionary before python saw it.  (Python reads file top to bottom).  Also because of the larger scale of this project indentation errors were a common issue, which of course meant the code did not run as intended.  Another thing that came up was clicking the link given from the code just gave me a blank page, it turns out I had a gr.block line was overriding what I intended to be seen.  There were also things I just fully did not know how to do, I was really struggling with connecting things to functions.  I needed to do some more looking reserch on how to connect for example "random_button.click".  I now understand it pretty much means "when this happens, run this function take these values in, and put results here".  All connections to the buttons follow that same pattern.

For testing, I tested using different value and making sure the program processed the values properly, using negative, duplicate, and between 2 and 20 numbers where allowed.  Empty inputs, putting letters in and decimals.

 Test Cases

| Test Case | Expected Result | Initial Result | Final Status |

| Sort 4, 6 ,5 ,7 | 4, 5, 6, 7 | Successful | Pass |

| Random list compared with pythons sorted() | same result | Successful | Pass |

| Duplicates and negatives 3,-1,3,0 | -1,0,3,3 | Never finished (>= instead of >) | Fixed |

| 2 numbers and 20 numbers|Accepted | Successful | Pass |

| Empty input | error message  | Successful | Pass |

| Letters | error message  | Successful | Pass |

| Run the program | Print out link  | Printed exit code 0 no link | fixed |

| open the app in browser | interface appears  | Blank page | fixed |



Opportunities
In the future, I would like to extend this application by:
- Adding merge sort and quick sort, the recursive sorting algorithms from class, so they can be compared with the simpler ones.
- adding a search mode that shows linear search and binary search on the sorted list.
- allowing the user to generate there own number of random numbers


Wins
I am particularly proud of successfully connecting the brightness slider to the image preview. I enjoyed experimenting with image processing and was surprised by how a few Python functions could create an interactive application.

Finding and fixing unexpected bugs also helped me become more confident in my programming and problem-solving abilities.

I am most proud about getting an interface out side of the PyCharm app working, before we only worked with like small little assignment's, but this made us make an interactive interface.  It is by far the most complex and most like I don't how to say it but, like proud of letting people see it.  It looks like something that would kind be okay to show to people who don't code and they would appreciate it. 


About the Developer 
Ben Aloia
First year queens student
Took coding classes in high school, but this by far the largest project done
first coding project with an interface, as well as being interactive

CISC-121 | Queen's University


Acknowledgements
CISC 121 "Gradio and Huggingface" lecture: the app follows the structure of the QR Code Maker example.
Gradio documentation
Matplotlib documentation
Claude
https://www.youtube.com/watch?v=eE7CamOE-PA
