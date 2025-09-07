# main.py

from exception import AgeException, SalaryException

def main():
    try:
        name = input("Enter the Name: ")
        age = int(input("Enter the Age: "))

        # Validate age
        if age < 18 or age > 50:
            raise AgeException()

        salary = float(input("Enter the Salary: "))

        # Validate salary
        if salary <= 0:
            raise SalaryException()

        gender = input("Enter the Gender(f/m): ")

        print("Registration Successful")

    except AgeException as ae:
        print(ae)
    except SalaryException as se:
        print(se)
    except ValueError:
        print("Invalid input. Please enter proper values.")
    finally:
        print("Best Wishes")


if __name__ == "__main__":
    main()
