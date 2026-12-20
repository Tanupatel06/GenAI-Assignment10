GenAI Assignment 10

Pandas: Series, DataFrame, Functions, Filtering & Analysis

Author: Tanu Patel
Language: Python 3
Core Library: Pandas
Environment: Visual Studio Code

⸻

Project Overview

This assignment demonstrates how Pandas can be used to organize, process, filter, analyze, and visualize tabular data.

The work is divided into nine tasks. The first eight tasks focus on student performance data, while the final task applies Pandas to a small sales analysis scenario.

Quick Navigation

* Learning Objectives
* Task Overview
* Project Structure
* Installation
* How to Run
* Expected Results
* Submission Checklist

Learning Objectives

By completing this assignment, the learner will be able to:

* Create and manipulate Pandas Series and DataFrames.
* Perform arithmetic and statistical operations on data.
* Filter and sort records using conditions.
* Group data and calculate summary statistics.
* Create basic plots using Pandas plotting methods.
* Analyze a small sales dataset.

Task Overview

Use the checkboxes to track your progress.

Task 1 — Pandas Series Basics

* [ ]	Create a Series from the given marks.
* [ ]	Display values, index, and data type.
* [ ]	Access the first element and last two elements.

Concepts: Series creation, indexing, and slicing.

Task 2 — Mathematical Operations on Series

* [ ]	Add 5 grace marks.
* [ ]	Subtract 2 marks.
* [ ]	Multiply marks by 1.05.
* [ ]	Divide marks by 2.
* [ ]	Display the result of each operation.

Concepts: Vectorized arithmetic operations.

Task 3 — Python Functionalities on Series

* [ ]	Find maximum, minimum, sum, and mean.
* [ ]	Apply a lambda function to check pass status (marks >= 70).
* [ ]	Count the number of students who passed.

Concepts: Series functions, lambda expressions, and conditions.

Task 4 — Create a DataFrame

* [ ]	Create a student DataFrame with Name, Marks, and Subject.
* [ ]	Display the first 3 rows and last 2 rows.
* [ ]	Display the DataFrame shape and column names.

Concepts: DataFrame creation and inspection.

Task 5 — Important DataFrame Functions

* [ ]	Display info(), describe(), head(), and tail().
* [ ]	Sort students by marks in descending order.
* [ ]	Reset the index after sorting.

Concepts: DataFrame inspection, sorting, and indexing.

Task 6 — Filtering & Conditional Selection

* [ ]	Select students scoring more than 75 marks.
* [ ]	Select students belonging to Math.
* [ ]	Select students scoring above average.
* [ ]	Select students who failed (marks < 70).

Concepts: Boolean conditions and row filtering.

Task 7 — Grouping & Basic Analysis

* [ ]	Calculate average marks per subject.
* [ ]	Count students per subject.
* [ ]	Find maximum marks per subject.

Concepts: groupby() and aggregate functions.

Task 8 — Pandas Plotting

* [ ]	Create a bar graph of student names and marks.
* [ ]	Create a line graph of marks.
* [ ]	Create a histogram of marks.

Concepts: Basic visualization using DataFrame.plot() and Series.plot().

Task 9 — Sales Data Analysis

* [ ]	Create the sales DataFrame.
* [ ]	Calculate total revenue and average daily revenue.
* [ ]	Find the day with the highest revenue.
* [ ]	Find days with revenue above average.
* [ ]	Plot revenue versus day.

Concepts: Data analysis, filtering, aggregation, and plotting.

Project Structure

Keep all task files and this README inside one main folder.

GenAI-Assignment10-TanuPatel/
├── Task1.py
├── Task2.py
├── Task3.py
├── Task4.py
├── Task5.py
├── Task6.py
├── Task7.py
├── Task8.py
├── Task9.py
└── README.md

If the assignment is maintained in one notebook or Python file instead, use the structure allowed by the assignment instructions.

Installation

Requirements

* Python 3
* Pandas
* Matplotlib backend for Pandas plotting

Install the required packages from the VS Code terminal:

python -m pip install pandas matplotlib

Pandas provides the plotting interface used in Task 8 and Task 9. Matplotlib is the rendering backend; no advanced Matplotlib customization is required.

How to Run

1. Open the project

Open the GenAI-Assignment10-TanuPatel folder in Visual Studio Code.

2. Open the terminal

Select Terminal → New Terminal.

3. Run a task

For example, run Task 7:

python Task7.py

Run Task 8:

python Task8.py

Run Task 9:

python Task9.py

Replace the filename with the task you want to execute. Run the command from the project folder.

4. View the output

* Text results appear in the terminal.
* Plot output depends on the Python environment. In a regular Python script, the plotting windows must be displayed by the plotting backend.
* If a required package is missing, install it using the command in the Installation section.

Expected Results

Student Data Analysis

The student dataset contains five records:

Name	Marks	Subject
Amit	78	Math
Neha	85	Math
Rahul	90	Science
Sneha	66	Science
Pooja	72	Math

Task 7 — Grouping Results

Subject	Average Marks	Student Count	Maximum Marks
Math	78.33	3	85
Science	78.00	2	90

Task 9 — Sales Analysis Results

Metric	Expected Result
Total revenue	7400
Average daily revenue	1480
Day with highest revenue	Thursday
Days above average	Tuesday, Thursday, Friday

