import pandas as pd

# Create student dictionary
students = {
    'Name': ['Amit', 'Neha', 'Rahul', 'Sneha', 'Pooja'],
    'Marks': [78, 85, 90, 66, 72],
    'Subject': ['Math', 'Math', 'Science', 'Science', 'Math']
}

df = pd.DataFrame(students)

# Display DataFrame information
print("DataFrame Information:")
print(df.info())

# Display First 5 rows of the DataFrame
print("\nFirst 5 Rows:")
print(df.head(5))

# Display Last 5 rows of the DataFrame
print("\nLast 5 Rows:")
print(df.tail(5))

# Sort DataFrame by Marks in descending order
sorted_df = df.sort_values(by='Marks', ascending=False)
print("\nDataFrame Sorted by Marks (Descending):")
print(sorted_df)    

# Reset the index of the sorted DataFrame
reset_index_df = sorted_df.reset_index(drop=True)
print("\nDataFrame with Reset Index:")
print(reset_index_df)