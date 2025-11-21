#Circle
import math
class circle:
    def area(self,r):
        a = math.pi* r ** 2
        return a
    def parameter(self,r):
        b = 2 * math.pi * r
        return b
       
obj = circle()
r = int(input("ender a r value"))
print("area is=",obj.area(r))
print("parameter is=",obj.parameter(r))


#2
from datetime import date,datetime 
class Person:
    def __init__(self,name,country,dob):
        self.name = name
        self.country = country
        self.dob = datetime.strptime(dob,  "%d/%m/%Y").date()
    def age(self):
        today = date.today()
        year = today. year - self.dob.year
        if (today.month, today.day) < (self.dob.month,self.dob.day):
            year -=1
        return year

a = Person("vasuki","India","06/04/2003")
print("name=",a.name)
print("country=",a.country)
print("age=",a.age())


#3
class cal:
    def add(self,a,b):
        c = a + b
        return c
    def sub(self,a,b):
        d = a - b
        return d
    def mul(self,a,b):
        x = a * b
        return x
    def div(self,a,b):
        y = a /b
        return y

obj = cal()
print("addition=",obj.add(5,8))
print("substraction=",obj.sub(79,56))
print("Multipilication=",obj.mul(5,2))
print("Division=",obj.div(10,2))

#4
class circle:
    def area (self,r):
        x = math.pi * r ** 2
        return x
    def perimeter(self,r):
        y = math.pi * r **2
        return y

class triangle:
    def triangle_area(self,b,h):
        A = 1/2 * (b * h)
        return A
    def triangle_perimeter(self,a,b,c):
        P = a + b + c
        return P
class square:
    def square_area(self,a):
        area = a **2
        return area
    def square_perimeter(self,a):
        perimeter = 4 * a
        return perimeter

obj = circle( )
r = int(input("enter a r value"))
print("area is =",obj.area(r))
print("perimeter is =",obj.perimeter(r))
    
obj = triangle()
b= int(input("enter a b value"))
h= int(input("enter a h value"))
a= int(input("enter a a value"))
c= int(input("enter a c value"))
print("triangle_area is=",obj.triangle_area(b,h))
print("triangle_perimeter is=",obj.triangle_perimeter(a,b,c))

obj = square()
a = int(input("enter a value"))
print("square_area=",obj.square_area(a))
print("square_perimeter=",obj.square_perimeter(a))
