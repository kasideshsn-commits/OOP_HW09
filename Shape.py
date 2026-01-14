from abc import ABC, abstractmethod
import math
class Shape(ABC):

    def __init__(self,name):
        self._name = name
        
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def printinfo(self):
        pass
class Circle(Shape):

    def __init__(self, name,radius):
        super().__init__(name)
        self._radius = radius
    def area(self):
        return math.pi * self._radius ** 2
    def printinfo(self):
        print(f"Shape: {self._name}, Radius: {self._radius}, Area: {self.area():.2f}")
class Cylinder(Circle):

    def __init__(self,name,radius,lenght):
        super().__init__(name,radius)
        self._lenght = lenght

    def volume(self):
        return self.area() * self._lenght
    def printinfo(self):
        print(f"Shape: {self._name}, Radius: {self._radius}, Length: {self._lenght}, Volume: {self.volume():.2f}")

class Rectangle(Shape):

    def __init__(self,name,width,height):
        super().__init__(name)
        self._width = width
        self._height = height
    def area(self):
        return self._width * self._height
    def printinfo(self):
        print(f"Shape: {self._name}, Width: {self._width}, Height: {self._height}, Area: {self.area():.2f}")

class Polygon(Rectangle):

    def __init__(self,name,width,height,n):
        super().__init__(name,width,height)
        self._n = n
    def volume(self):
        return self.area() * self._n
    def printinfo(self):
        print(f"Shape: {self._name}, Width: {self._width}, Height: {self._height}, N: {self._n}, Volume: {self.volume():.2f}")

c = Circle("Circle1", 5)
c.printinfo()

cy = Cylinder("Cylinder1", 3, 7)
cy.printinfo()

r = Rectangle("Rectangle1", 4, 6)
r.printinfo()

p = Polygon("Polygon1", 2, 3, 4)
p.printinfo()