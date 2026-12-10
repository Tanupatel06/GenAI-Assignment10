import pandas as pd 

# Create a Pandas Series
marks = pd.Series([78, 85, 90, 66, 72])

# Add 5 grace marks
grace_marks = marks + 5
print("Marks after adding 5 grace marks:")
print(grace_marks)

# Subtract 2 marks
reduced_marks = marks - 2
print("\nMarks after subtracting 2:")
print(reduced_marks)

# Multiply marks by 1.05
increased_marks = marks * 1.05
print("\nMarks after multiplying by 1.05:")
print(increased_marks)

# Divide marks by 2
half_marks = marks / 2
print("\nMarks after dividing by 2:")
print(half_marks)