#degree to radian
import math
degree =int(input("enter a degree value"))
C = math.radians(degree)
print("degree to radions=",C)

#Radian to degree
import math
radians =int(input("Enter a radians value"))
c = math.degrees(radians)
print("Radian to degree=",c)

#area of a trapezoid
import math
a =int(input("enter a A value"))
b =int(input("enter a B value"))
h =int(input("enter a height value"))
trapezoid = ((a+b/2)*h)
print("area of a trapezoid value is =",trapezoid)

#Area of a parallelogram
import math
b =int(input("enter a breath value"))
h =int(input("enter a Height value"))
Area_of_a_parallelogram = b * h
print("Area_of_a_parallelogram is =",Area_of_a_parallelogram)

#surface volume and cylinder
import math
r = int (input("enter a area value"))
h =int(input("enter a height value"))
area_of_a_cylinder = (2*math.pi*r*h) + (2*math.pi*r**2)
print("area_of_a_cylinder=",area_of_a_cylinder)
surface_volume = math.pi*h*r**2
print("surface_volume=",surface_volume )


#area of a sphere
import math
area = int(input("enter a area value"))
area_of_a_sphere =4*math.pi*area**2
print("area_of_a_sphere=",area_of_a_sphere)
surface_volume =(4/3)*math.pi*area**3
print("surface_volume=",surface_volume)

#length of an angle
import math
area = int(input("enter a area value"))
length_of_an_angle = 2 * math.pi *area
print("length_of_an_angle is=",length_of_an_angle)

#maximum
import math
Number =[1,2,3,4,5]
maximum = max(Number)
print("maximum of the number=",maximum)

#minimum
import math
Number =[1,9,6,7,0]
Minimum = min(Number)
print("Minimun of the number=",Minimum)

#distance
import math
a1 =int(input("enter a a1 value"))
b1 =int(input("enter a b1 value"))
a2 =int(input("enter a a2 value"))
b2 =int(input("enter a b2 value"))
d = math.sqrt((a2 - a1)**2) + ((b2 - b1)**2)
print("distance two point=",d)

#combination
fact = 1
num = int(input("enter a n value"))
for i in range(1,num+1):
    fact =fact * i
print("combination is=",fact)


#Distance
import math
a = [1,2,3,4]
b = [5,6,7,8]
distance = math.dist(a,b)
print("Distace =",distance)


#radian
degree = int(input("enter a degree value"))
radian = degree*[math.pi/180]
print("radian is =",radian)
