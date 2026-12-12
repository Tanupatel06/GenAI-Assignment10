import pandas as pd

# Create Pandas Series
marks = pd.Series([78, 85, 90, 66, 72])

# Maximum marks
print("Maximum Marks:", marks.max())

# Minimum marks
print("Minimum Marks:", marks.min())

# Sum of marks
print("Total Marks:", marks.sum())

# Mean marks
print("Average Marks:", marks.mean())

# Check whether each student has passed
pass_status = marks.apply(lambda x: x >= 70)

print("\nPass Status:")
print(pass_status)

# Count passed students
passed_students = pass_status.sum()

print("\nNumber of Students Passed:", passed_students)