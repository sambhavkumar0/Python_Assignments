import math
from shape import Shape

class Circle(Shape):
    def __init__(self, radius: float):
        self.__radius = 0.0
        self.set_radius(radius)

    def set_radius(self, radius):
        self.__radius = float(radius)

    def get_radius(self):
        return self.__radius

    def calculate_area(self):
        return math.pi * self.__radius * self.__radius
