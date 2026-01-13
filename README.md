# Mark Zuckerberg ASCII Art Project 🎨

## Project Purpose
This project is part of the **Minor-II assessment** for the 3rd Semester AI/ML course. The objective was to demonstrate a strong understanding of core Python concepts—specifically **loops** and **conditional statements**—by creating an ASCII-style portrait of a famous personality.

I chose **Mark Zuckerberg** as my subject. The goal was to build his facial features using mathematical logic and coordinate geometry rather than simply printing a pre-made string or using image-processing libraries.

## How the Code Works
The program treats the terminal output as a 2D grid (Cartesian coordinate system) with a width of 60 and a height of 40.

1.  **Grid Traversal**: It uses nested `for` loops. The outer loop iterates through the rows (`y`), and the inner loop iterates through the columns (`x`).
2.  **Feature Logic**: Inside the loops, conditional `if-else` statements determine which character to print at each `(x, y)` coordinate:
    * **Head**: Defined by the circle equation $(x-h)^2 + (y-k)^2 < r^2$ to create a round face shape using `#`.
    * **Hair**: A specific rectangular region at the top of the head filled with `*`.
    * **Eyes**: Two distinct rectangular zones positioned symmetrically.
    * **Nose**: A vertical line of asterisks in the center of the face.
    * **Mouth**: A horizontal line of asterisks near the bottom of the face circle.
    * **Shirt**: A block of `#` characters at the bottom to represent the shoulders/shirt.
3.  **Rendering**: The program builds the image line by line and prints it to the console.

## How to Run the Program
1.  Ensure you have Python installed on your system.
2.  Clone this repository or download the `mark.py` file.
3.  Open your terminal or command prompt.
4.  Navigate to the folder containing the file.
5.  Run the following command:
    ```bash
    python mark.py
    ```
