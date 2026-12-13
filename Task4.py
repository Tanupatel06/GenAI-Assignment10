import pandas as pd

# Create student dictionary
students = {
    'Name': ['Amit', 'Neha', 'Rahul', 'Sneha', 'Pooja'],
    'Marks': [78, 85, 90, 66, 72],
    'Subject': ['Math', 'Math', 'Science', 'Science', 'Math']
}

# Convert dictionary into DataFrames
df = pd.DataFrame(students)

# Print complete DataFrame
print("Student DataFrame:")
print(df)

# Print first 3 rows
print("\nFirst 3 Rows:")
print(df.head(3))

# Print last 2 rows
print("\nLast 2 Rows:")
print(df.tail(2))

# Print DataFrame shape
print("\nDataFrame Shape:")
print(df.shape)

# Print column names
print("\nColumn Names:")
print(df.columns)
