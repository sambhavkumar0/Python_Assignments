def funny_string(string):
    """Return 'Funny' or 'Not funny' depending on string rules"""
    L = len(string)

    # Constraint check
    if L < 2 or L > 50:
        return "Invalid string"

    # Create reverse string
    str2 = string[::-1]

    # Check differences
    for i in range(1, L):
        if abs(ord(string[i]) - ord(string[i-1])) != abs(ord(str2[i]) - ord(str2[i-1])):
            return "Not funny"

    return "Funny"


# Main program
s = input("Enter the string:")

result = funny_string(s)
print(result)
