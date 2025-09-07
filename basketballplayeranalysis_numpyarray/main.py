import numpy as np

# Step 1: Collect John's points for 4 quarters
print("Enter John's points for each quarter:")

points = []
for quarter in range(1, 5):        # 4 quarters
    row = []
    for point in range(1, 5):      # 4 points per quarter
        val = int(input(f"Quarter {quarter}, Point {point}: "))
        row.append(val)
    points.append(row)

# Step 2: Convert list into numpy array (4x4)
john_statistics = np.array(points)

# Step 3: Calculate total points in first 2 quarters (rows 0 & 1)
total_first_two_quarters = john_statistics[0:2, :].sum()

# Step 4: Calculate average points in last quarter (row 3)
average_last_quarter = john_statistics[3, :].mean()

# Step 5: Display results
print("\nJohn's Statistics:")
print(john_statistics)

print(f"\nTotal points scored by John in the first 2 quarters : {total_first_two_quarters:.2f}")
print(f"Average points scored by John in the last quarter: {average_last_quarter:.2f}")
