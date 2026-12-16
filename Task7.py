import pandas as pd

# Create student dictionary
students = {
    'Name': ['Amit', 'Neha', 'Rahul', 'Sneha', 'Pooja'],
    'Marks': [78, 85, 90, 66, 72],
    'Subject': ['Math', 'Math', 'Science', 'Science', 'Math']
}

df = pd.DataFrame(students)

# Average Marks per Subject
average_marks_per_subject = df.groupby('Subject')['Marks'].mean()
print("\nAverage Marks per Subject:")
print(average_marks_per_subject)

# Count of Students per Subject
student_count_per_subject = df['Subject'].value_counts()
print("\nCount of Students per Subject:")
print(student_count_per_subject)

# Find Maximum Marks per Subject
max_marks_per_subject = df.groupby('Subject')['Marks'].max()
print("\nMaximum Marks per Subject:")
print(max_marks_per_subject)