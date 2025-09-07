import numpy as np

# Step 1: Get number of days
n = int(input("Enter the number of days: "))

# Step 2: Take temperature records as input
print(f"\nEnter temperature records for {n} days:")
temperatures = np.zeros(n)   # create array

for i in range(n):
    temperatures[i] = float(input(f"Day {i+1}: "))

# Step 3: Calculate required statistics
mean_temp = np.mean(temperatures)
highest_day = np.argmax(temperatures) + 1   # +1 because days start from 1
lowest_day = np.argmin(temperatures) + 1

highest_temp = temperatures[highest_day - 1]
lowest_temp = temperatures[lowest_day - 1]

# Step 4: Sort days by temperature
sorted_indices = np.argsort(temperatures)   # gives sorted indices
sorted_days = sorted_indices + 1            # convert indices to day numbers

# Step 5: Display results
print("\nTemperature Records for the City:")
print(temperatures)

print(f"\nMean Temperature for {n} Days: {mean_temp:.2f}")
print(f"Day with the Highest Temperature: Day {highest_day} Temperature: {highest_temp}")
print(f"Day with the Lowest Temperature: Day {lowest_day} Temperature: {lowest_temp}")

print("\nDays Sorted by Temperature (Ascending Order):")
for idx in sorted_indices:
    print(f"Day {idx+1}: Temperature {temperatures[idx]}")
