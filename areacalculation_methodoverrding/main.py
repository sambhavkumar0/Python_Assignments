from circle import Circle
from rectangle import Rectangle
from triangle import Triangle

def main():
    shape_type = input("Enter the type of shape: ").strip()
    st = shape_type.lower()
    if st == 'circle':
        radius = float(input("Enter the radius: ").strip())
        obj = Circle(radius)
        area = obj.calculate_area()
        print(f"The area of Circle is: {area:.2f}")
    elif st == 'rectangle':
        length = float(input("Enter the length: ").strip())
        breadth = float(input("Enter the breadth: ").strip())
        obj = Rectangle(length, breadth)
        area = obj.calculate_area()
        print(f"The area of the Rectangle is: {area:.2f}")
    elif st == 'triangle':
        base = float(input("Enter the base: ").strip())
        height = float(input("Enter the height: ").strip())
        obj = Triangle(base, height)
        area = obj.calculate_area()
        print(f"The area of Triangle is: {area:.2f}")

if __name__ == "__main__":
    main()
