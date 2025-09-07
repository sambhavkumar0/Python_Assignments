from shape import Shape

class Triangle(Shape):
    def __init__(self, base: float, height: float):
        self.__base = 0.0
        self.__height = 0.0
        self.set_base(base)
        self.set_height(height)

    def set_base(self, base):
        self.__base = float(base)

    def get_base(self):
        return self.__base

    def set_height(self, height):
        self.__height = float(height)

    def get_height(self):
        return self.__height

    def calculate_area(self):
        return 0.5 * self.__base * self.__height
