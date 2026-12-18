import pandas as pd
import matplotlib.pyplot as plt

# Create student dictionary
students = {
    'Name': ['Amit', 'Neha', 'Rahul', 'Sneha', 'Pooja'],
    'Marks': [78, 85, 90, 66, 72],
    'Subject': ['Math', 'Math', 'Science', 'Science', 'Math']
}

df = pd.DataFrame(students)

# Plot Bar Graph of Students and their Marks
df.plot(x='Name', y='Marks', kind='bar', title='Students and their Marks',)
plt.show

# Line Graph of Students and their Marks
df.plot(x='Name', y='Marks', kind='line', title='Students and their Marks')
plt.show()

# Histogram of Marks
df['Marks'].plot(kind='hist', title='Distribution of Marks')
plt.show()