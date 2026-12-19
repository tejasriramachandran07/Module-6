from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass

class Rectangle(Shape):
    length = 10
    breadth = 5

    def calculate_area(self):
        print("Area of Rectangle:", self.length * self.breadth)

class Circle(Shape):
    radius = 7

    def calculate_area(self):
        print("Area of Circle:", 3.14 * self.radius * self.radius)

r = Rectangle()
r.calculate_area()

c = Circle()
c.calculate_area()
