import json

def filter_customers(loan_type):
    """
    Filters and displays customer details from 'loan.json' based on the loan type.

    Args:
        loan_type (str): The type of loan to filter by.
    """
    try:
        # Open and load the JSON file
        with open('loan.json', 'r') as file:
            data = json.load(file)

        # A list to store customers who match the criteria
        found_customers = []

        # Iterate through each customer in the JSON data
        for customer in data['customers']:
            # Iterate through each loan for the current customer
            for loan in customer['loans']:
                # Check for a case-insensitive match of the loan type
                if loan['loan_type'].lower() == loan_type.lower():
                    # If a match is found, add the relevant details to our list
                    found_customers.append({
                        'account': customer['Account_Number'],
                        'name': customer['customer_name'],
                        'amount': loan['loan_amount']
                    })

        # Check if any customers were found
        if found_customers:
            print("Loan Details")
            # Print a formatted header
            print(f"{'Account_Number':<20}{'Customer_Name':<20}{'Loan_Amount'}")
            # Print the details for each found customer
            for customer_details in found_customers:
                print(f"{customer_details['account']:<20}{customer_details['name']:<20}{customer_details['amount']}")
        else:
            # If the list is empty, no customers were found
            print("No customers available")

    except FileNotFoundError:
        print("Error: The 'loan.json' file was not found.")
    except json.JSONDecodeError:
        print("Error: The 'loan.json' file is not a valid JSON file.")
    except KeyError:
        print("Error: The JSON file has an invalid structure.")


# 1. Get the loan type from user input
print("Enter the loan type")
loan_type = input()

# 2. Call the function with the user's input
filter_customers(loan_type)