import re

def extract_numbers(s: str):
    return re.findall(r"\b\d+\b", s)

# I/O
s = input("Enter the statement: ")
print(extract_numbers(s))
