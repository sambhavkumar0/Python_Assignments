# Get inputs
subject1 = int(input("Enter marks for subject1: "))
subject2 = int(input("Enter marks for subject2: "))
subject3 = int(input("Enter marks for subject3: "))

# Lambda function to calculate percentage
cal = lambda s1, s2, s3: (s1 + s2 + s3) / 300 * 100

# Call lambda and display result
percentage = cal(subject1, subject2, subject3)
print("Percentage is", percentage)
