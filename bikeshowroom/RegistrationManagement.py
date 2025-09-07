from Bill import Bill

class RegistrationManagement:
    """
    Utility class to manage bill processing and validation.
    """
    def __init__(self):
        self.bill_list = []

    def validate_registration_number(self, reg_no):
        """
        Validates the registration number based on the given rules.
        """
        if len(reg_no) == 10 and reg_no.startswith("KL52") and reg_no[-2:].isdigit():
            return True
        else:
            return "Invalid Registration Number"

    def add_bill_details(self, bill_no, reg_no, con_name, mob_no):
        """
        Creates a Bill object, sets its attributes, and adds it to the bill_list.
        """
        bill_obj = Bill()
        # The calling function is now responsible for type conversion
        bill_obj.set_bill_number(bill_no)
        bill_obj.set_registration_number(reg_no)
        bill_obj.set_consumer_name(con_name)
        bill_obj.set_mobile_number(mob_no)
        self.bill_list.append(bill_obj)

    def view_bill_by_registration_number(self, reg_no):
        """
        Searches for a bill by registration number in the bill_list.
        Returns the Bill object if found, otherwise returns 0.
        """
        for bill in self.bill_list:
            if bill.get_registration_number() == reg_no:
                return bill
        return 0