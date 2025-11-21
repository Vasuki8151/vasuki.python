#1
from abc import ABC,abstractmethod
class Animal(ABC):
    @abstractmethod
    def makes_sound(self):
        pass

class Lion(Animal):
    def makes_sound(self):
        super().makes_sound()
        print("lion sounds is roar")

class Tiger(Lion):
    def makes_sound(self):
        super().makes_sound()
        print("Tiger sound is roar")
    
obj = Tiger()
obj.makes_sound()


#2
from abc import ABC,abstractmethod
class shape(ABC):
    @abstractmethod
    def calculatearea(self,area):
        pass
    @abstractmethod
    def calculateperimeter(self,perimeter):
        pass

class circle(shape):
    def __init__(self, r):
        self.r = r
    def calculatearea(self):
        return 3.1459 * self. r **2
    def calculateperimeter(self):
        return 2 * 3.1459 * self.r

class Triangle(shape):
    def __init__(self,b,h,a,c):
        self.b = b
        self.h = h
        self.a = a
        self.c = c
    def calculatearea(self):
        return 1/2 * self.b * self.h
    def calculateperimeter(self):
        return self.a + self.b + self. c

obj1 = circle(2)
obj2 = Triangle(4,5,8,9)

print("circle_area",obj1.calculatearea())
print("circle_perimeter",obj1.calculateperimeter())
print("Triangle_area",obj2.calculatearea())
print("Triangle_perimeter",obj2.calculateperimeter())

#3
from abc import ABC,abstractmethod
import math
class shape(ABC):
    @abstractmethod
    def calculatevolume(self,volume):
        pass

class Cylinder(shape):
    def __init__(self,radius,height):
        self.radius = radius
        self.height = height
    def calculatevolume(self):
        return math.pi * self.height * self.radius **2 

class cone(shape):
    def __init__(self,radius,height):
        self.radius = radius
        self.height = height
    def calculatevolume(self):
        return math.pi * self.radius **2 * self.height/3

class sphere(shape):
    def __init__(self,radius):
        self.radius = radius
    def calculatevolume(self):
        return 4/3 * math.pi * self.radius ** 3

obj1 = Cyclinder(2,4)
obj2 = cone(9,7)
obj3 = sphere(8)

print("circle_volume",obj1.calculatevolume())
print("cone_volume",obj2.calculatevolume())
print("sphere_volume",obj3.calculatevolume())
