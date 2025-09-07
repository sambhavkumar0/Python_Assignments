# farewell.py

import greet   # Step 3: Import module

# Get input from user
name = input("Enter the senior's name: ")

# Print greeting message
print(greet.message, end=' ')
greet.greet(name)

# Print documentation string
print("Documentation string:", greet.greet.__doc__)
