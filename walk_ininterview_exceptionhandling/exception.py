# exception.py

class AgeException(Exception):
    def __init__(self, message="Registration Failed. Age should be greater than 18 and less than 50"):
        super().__init__(message)


class SalaryException(Exception):
    def __init__(self, message="Registration Failed. Salary cannot be a negative number or zero"):
        super().__init__(message)
