class MonthlyExpense:
    def __init__(self):
        self.__household_exp=0.0
        self.__medical_exp=0.0
        
    def get_household_exp(self):
        return self.__household_exp
        
    def set_household_exp(self,household_exp):
        self.__household_exp=household_exp
        
    def get_medical_exp(self):
        return self.__medical_exp
        
    def set_medical_exp(self,medical_exp):
        self.__medical_exp=medical_exp 
    
    def calculateNovemberMonthExpense(self):
        #Write your code here
        return float(self.get_household_exp()) + float(self.get_medical_exp())
        
        
        return #TODO provide return value as per the question description
        
    
    def calculateDecemberMonthExpense(self):
        #Write your code here
        return float(self.get_household_exp()) + float(self.get_medical_exp())
        
        
        return #TODO provide return value as per the question description
        
    
    def __add__(self,exp_obj):
        #Write your code here
        res = MonthlyExpense()
        res.set_household_exp(float(self.get_household_exp()) + float(exp_obj.get_household_exp()))
        res.set_medical_exp(float(self.get_medical_exp()) + float(exp_obj.get_medical_exp()))
        return res  #TODO Replace this return value with yours
        
    
    def calculateTotalExpense(self):
        #Write your code here
        return float(self.get_household_exp()) + float(self.get_medical_exp())
        
        
        return  #TODO provide return value as per the question description
       
     
def main():
    #Write your code here
    nov = MonthlyExpense()
    nov.set_household_exp(float(input("Enter the Household expense of November (in $): ")))
    nov.set_medical_exp(float(input("Enter the Medical expense of November (in $): ")))
    nov_total = nov.calculateNovemberMonthExpense()

    dec = MonthlyExpense()
    dec.set_household_exp(float(input("Enter the Household expense of December (in $): ")))
    dec.set_medical_exp(float(input("Enter the Medical expense of December (in $): ")))
    dec_total = dec.calculateDecemberMonthExpense()

    print(f"\nNovember Expenses (in $): {nov_total}")
    print(f"December Expenses (in $): {dec_total}")

    combined = nov + dec
    total = combined.calculateTotalExpense()
    print(f"Total Expenses for the month of Nov and Dec (in $): {total}")
    
    
    return 

if __name__=="__main__":
    main()
