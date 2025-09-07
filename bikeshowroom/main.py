import sys
from RegistrationManagement import RegistrationManagement

def main():
    """
    Main function to drive the program.
    """
    reg_mgmt = RegistrationManagement()
    
    file_name = input("Enter the file name\n")
    
    try:
        with open(file_name, 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) == 4:
                    bill_no_str, reg_no, con_name, mob_no_str = parts
                    
                    validation_result = reg_mgmt.validate_registration_number(reg_no)
                    
                    if validation_result is True:
                        # Convert string data to the correct types before passing
                        bill_number_int = int(bill_no_str)
                        mobile_number_int = int(mob_no_str)
                        reg_mgmt.add_bill_details(bill_number_int, reg_no, con_name, mobile_number_int)
                    else:
                        print(validation_result)

    except FileNotFoundError:
        print(f"Error: The file '{file_name}' does not exist. Please check the name and try again.")
        sys.exit()
        
    print(f"\nThe number of valid records is {len(reg_mgmt.bill_list)}\n")
    
    search_reg_no = input("Enter the Registration Number\n")
    
    found_bill = reg_mgmt.view_bill_by_registration_number(search_reg_no)
    
    if found_bill == 0:
        print("No records found")
    else:
        print(f"Bill Number {found_bill.get_bill_number()}")
        print(f"Customer Name {found_bill.get_consumer_name()}")
        print(f"Phone Number {found_bill.get_mobile_number()}")


if __name__ == "__main__":
    main()