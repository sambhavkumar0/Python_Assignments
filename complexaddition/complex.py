class Addition:
    def __init__(self):
        self.__real=0
        self.__img=0
        
    def get_real(self):
        return self.__real
        
    def set_real(self,real):
        self.__real=real
        
    def get_img(self):
        return self.__img
        
    def set_img(self,img):
        self.__img=img 
    
    def addRealPart(self,obj1,obj2):     
        #write your code here 
        return obj1.get_real() + obj2.get_real()
   
    def addImaginaryPart(self,obj1,obj2):
        #write your code here 
        return obj1.get_img() + obj2.get_img()
    
    def __add__(self,oth_obj):
        #write your code here 
        res = Addition()
        res.set_real(self.get_real() + oth_obj.get_real())
        res.set_img(self.get_img() + oth_obj.get_img())
        return res
 
    def __str__(self):
        #write your code here 
        return f"{self.get_real()} + {self.get_img()}i"
 
def main():
    
    #Fill your code here
    print("Enter the real and imaginary parts of the first complex number:")
    r1 = int(input().strip())
    i1 = int(input().strip())
    print("Enter the real and imaginary parts of the second complex number:")
    r2 = int(input().strip())
    i2 = int(input().strip())

    obj1 = Addition()
    obj1.set_real(r1)
    obj1.set_img(i1)

    obj2 = Addition()
    obj2.set_real(r2)
    obj2.set_img(i2)

    real_sum = obj1.addRealPart(obj1, obj2)
    img_sum = obj1.addImaginaryPart(obj1, obj2)

    print(f"Real part addition: {real_sum}")
    print(f"Imaginary part addition: {img_sum}")

    result = obj1 + obj2
    print(f"Complex Number: {result}")
 
if __name__=="__main__":
    main()      
