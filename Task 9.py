#Fruits
Fruits=[ ]
Value =(input("Enter a fruits name"))
Fruits.append(Value)
print("Fruits=",Fruits)


#Add and Remove
Fruits =["Apple","Orange","Mango","Graphes"]
Value =(input("Enter a fruits name"))
Fruits.append(Value)
print("add fruits=",Fruits)
element =(input("Enter a remove element"))
conf =int(input("If you remove the element 1 is remove, 2 not remove"))
if conf ==1:
    Fruits.remove(element)
    print("Remove fruits=",Fruits)
else:
    print("It's not the remove")

#max and min
Num =input("Enter a number")
print("Maximum=",max(Num))
print("Minimum=",min(Num))

#sort
Num =[1,9,4,5,8,0]
Num.sort()
print("Ascending num=",Num)

#add Two list
a =[1,8,4,5,60]
b =[2,5,6,8,90]
c = a + b
print("add=",c)

#Cities
Cities =[]
count =int(input("Enter the count"))
for c in range(count):
    value=input("Enter a city names")
    Cities.append(value)
print(Cities)
    

#Sum
sum =0
Numbers =[1,3,4,7,2,7]
for i in Numbers:
    sum += i
print("sum=",sum)

#Even
even =[]
even =0
odd =0
Num =[1,2,3,4,5,6,7,8]
for i in Num:
    if i%2==0:
        even+=1
    else:
        odd +=1
print("Total number of even=",even)

#square
squares = [ ]
for i in range(1,6):
    squares.append(i ** 2)
print("squares:",squares)

#Reverse
numbers = [1,2,3,4,5]
reversed_list =[ ]
for i in range(len(numbers)-1,-1,-1):
    reversed_list.append(numbers[i])
print("Reversed_list=",reversed_list)


#Colors
Colors =("Blue,White,Black,orange,Green")
print(tuple(Colors))

#Elements
elements =[10,20,30,40,50]
print("elements of first=",elements[0])
print("elements of last=",elements[4])


#length
a =input("Enter a length value")
print("length of a tuple=",len(a))

#Check value
value =(10,20,25,30,35)
b=list(value)
Element =int(input("Enter a remove element"))
conf =int(input("If you remove the element 1 is remove ,2 not remove"))
if conf==1:
    b.remove(Element)
    print("Check a exists=",tuple(b))
else:
    print(tuple(b))

#Concatenate
a =(1,2,3)
b=(4,5,6)
d =a + b
print("Concatenate two tuples=",tuple(d))

#Index
Number =(1,2,3,2,4,2,5)
a =Number.count(2)
b =Number.index(2)
print("Count of 2=",(a))
print("Intex of 2=",(b))

#convert Tuple
Number =(1,2,3,2,4,2,5)
a = list(Number)
a.append(9)
print("Add one element=",a)

#slice Tuple
num =(10,20,30,40,50,60)
a =num[2:5]
print("middle three numbers=",a)


#Unpack
value =('Apple','Banana','Cherry')
(a,b,c) =value
print("unpack value is=",a)

#nested tuple
student =("Vasuki",22,63792269,("Paramakudi","Ramnad"))
print(student[0])
print(student[1])
print(student[2])
print(student[3])


#elements
elements =(5,1,15,20,25)
for i in elements:
    if i ==elements:
        print("element in tuple=",tuple(elements))


#sum
sum =0
numbers =(1,2,3,4,5)
for i in numbers:
    sum +=i
print("sum of numbers=",sum)

#character
letters =('A','B','C','D')
for ch in letters:
    print(ch)


#even
even =0
numbers =[10,11,12,13,14,15]
for i in numbers:
    if i%2==0:
        print("Even numbers=",i)

#odd
odd =[]
odd =0
numbers =(1,2,3,4,5,6,7)
for i in numbers:
    if i %1==0:
        odd +=1
    else:
        even +=1
print("Odd numbers=",odd)
        

#smallest number
smallest =numbers[0]
numbers =(45,12,89,33,67)
for i in numbers:
    if i  < smallest:
        smallest = i
print("smallest number=",smallest)

#multiply
numbers =[2, 3, 4, 5]
for i in numbers:
    a = i * numbers
print("multiplfy all numbers=",a)

#uppercase
Items =("apple","banana","grapes")
for i in Items:
    a =i.upper()
print("uppercase of items=",a)

 #count volwels
Text =input("Enter a value")
vowels =("aeiou")
count=0
for ch in vowels:
    if ch in vowels:
        count +=1
print("Number of vowels=",count)

#intex
numbers =(100,200,300,400)
for i in range(len(numbers)):
    print("Index=",i)
    print("value=",numbers[i])
