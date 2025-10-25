import matplotlib.pyplot as plt

# Define data
region = ["North", "South", "East", "West"]
sales = [200, 400, 500, 800]

# Create pie chart
plt.pie(sales, labels=region, autopct='%1.1f%%', colors=['orange', 'blue', 'yellow', 'green'])

# Add title
plt.title("Sales in Regions")
plt.legend()
# Show chart
plt.show()
