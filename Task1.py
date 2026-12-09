import pandas as pd

# Create a Pandas Series
marks = pd.Series([78, 85, 90, 66, 72])

# Print Series information
print("Series Values:")
print(marks.values)

print("\nIndex:")
print(marks.index)

print("\nData Type:")
print(marks.dtype)

# Access elements
print("\nFirst Element:")
print(marks.iloc[0])

print("\nLast Two Elements:")
print(marks.iloc[-2:])