import re

def is_valid(emp_id: str) -> bool:
    return re.fullmatch(r'(DH|DM)-\d{4}', emp_id) is not None

emp = input("Enter the employee id:")
if is_valid(emp):
    print("The employee id is valid")
else:
    print("The employee id is invalid")
