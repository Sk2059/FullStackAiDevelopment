import math

class Shape:

    def __init__(self):
        self.name = "Shape"

    def area(self):
        pass

    def perimeter(self):
        pass

class Circle(Shape):
    def __init__(self,radius):
        super().__init__()
        print("inherited name: ",self.name)
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius

class Rectangle(Shape):
    def __init__(self,width,height):
        super().__init__()
        print("inherited name: ",self.name)
        self.width = width
        self.height = height

    def area(self):
        return self.width*self.height

    def perimeter(self):
        return 2* (self.width + self.height) 


create_circle = Circle(5)
create_rectangle = Rectangle(4,5)
circle_area = create_circle.area()
print("Circle Area: ",circle_area)
circle_perimeter = create_circle.perimeter()
print("Circle Perimeter: ",circle_perimeter)