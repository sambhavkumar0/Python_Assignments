from shape import Shape

class Rectangle(Shape):
    def __init__(self, length: float, breadth: float):
        self.__length = 0.0
        self.__breadth = 0.0
        self.set_length(length)
        self.set_breadth(breadth)

    def set_length(self, length):
        self.__length = float(length)

    def get_length(self):
        return self.__length

    def set_breadth(self, breadth):
        self.__breadth = float(breadth)

    def get_breadth(self):
        return self.__breadth

    def calculate_area(self):
        return self.__length * self.__breadth
