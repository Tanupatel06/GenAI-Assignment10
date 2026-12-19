import pandas as pd
import matplotlib.pyplot as plt

# Create the sales DataFrame
sales = {
    'Day': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'],
    'Revenue': [1200, 1500, 900, 2000, 1800]
}

sales_df = pd.DataFrame(sales)

# 1. Total revenue
total_revenue = sales_df['Revenue'].sum()
print("Total revenue:", total_revenue)

# 2. Average daily revenue
average_revenue = sales_df['Revenue'].mean()
print("Average daily revenue:", average_revenue)

# 3. Day with highest revenue
highest_revenue_day = sales_df.loc[
    sales_df['Revenue'].idxmax(), 'Day'
]
print("Day with highest revenue:", highest_revenue_day)

# 4. Days where revenue is greater than average
above_average = sales_df[sales_df['Revenue'] > average_revenue]
print("Days with revenue above average:")
print(above_average)

# 5. Plot revenue vs day
sales_df.plot(x='Day', y='Revenue', kind='line', title='Daily Revenue')
plt.show()
