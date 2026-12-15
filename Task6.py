import pandas as pd

# Create student dictionary
students = {
    'Name': ['Amit', 'Neha', 'Rahul', 'Sneha', 'Pooja'],
    'Marks': [78, 85, 90, 66, 72],
    'Subject': ['Math', 'Math', 'Science', 'Science', 'Math']
}

df = pd.DataFrame(students)

# Display Students who Scored more than 75
print("\nStudents who Scored more than 75:")
high_scorers = df[df['Marks'] > 75]
print(high_scorers)

#Display Students Belonging to Subject Math
print("\nStudents Belonging to Subject Math:")
Math_Belonging = df[df['Subject'] == 'Math']
print(Math_Belonging)

# Display Students who Scored more than 75
print("\nStudents who Scored more than Average Marks:")
More_than_Average = df[df['Marks'] > 78.2]
print(More_than_Average)

# Display Students who failed 
print("\nStudents who Failed:")
Failed_Student = df[df['Marks'] < 70]
print(Failed_Student)
