#Set
a ={ }
b =list(a)
count =int(input("enter a how many numbrs want"))
for i in range(count):
    value =input("enter a value")
    b.append(value)
print("set value=",set(b))

#size
count={ }
count =int(input("enter a how many numbers want"))
for i in range (count):
    value =input("enter a vals")
    a =len(value)
print("size of a set=",a) 


#Remove items
a ={ }
b =list(a)
count=int(input("enter a how many numbers want"))
for i in range (count):
    value =input("Enter a value")
    b.append(value)
    print(tuple(b))
    Element =(input("Enter a elements do you want"))
    conf =int(input("if remove the Element 1 is remove,2 not remove"))
if conf ==1:
    b.remove(Element)
    print(set(b))
else:
    print(tuple(b))


#At least one element
a =(input("Enter a A value"))
b =(input("Enter a B value"))
set1 =set(a)
set2 =set(b)
if set1 & set2:
    print("yes, At least one element in commmon")
else:
    print("No, They have no elements in common")


#Common element
a =input("enter a A value")
b =input("enter a B value")
c =input("enter a C value")
set1 =set(a)
set2 =set(b)
set3 =set(c)
Num =set1.intersection(set2) & set2.intersection(set3) & set1.intersection(set3)
print("Commmon elements=",Num)

#Diffence
a =input("Enter a A value")
b =input("Enter a B value")
set1 =set(a)
set2 =set(b)
difference =set1.symmetric_difference(set2)
print("difference two list=",difference)

#Covert set to tuple
Element1 =input("Enter a elements value")
set1 =set(Element1)
Tuple1 = tuple(set1)
print("Set to tuple=",Tuple1)
element2 =input("Enter a elements value")
Tuple2 =tuple(element2)
set2 =set(Tuple2)
print("Tuple to set=",set2)


#set to list
Elements =input("Enter a elements value")
set =set(Elements)
Setlist =list(set)
print("Set to list=",Setlist)

#string to set
Elements =input("enter a Elements value")
string =str(Elements)
stringtoset =string(Elements)
print("String to set=",stringtoset)

#set to string
Text =input("enter  a text value")
set =set(Text)
string ='Vasuki'.join(set)
print("Set to string=",string)

#set to dictionary
Text =input("entet a Text value")
set =set(Text)
Dicitionary ={item:len(item) for item in set}
print("Set to Dicitionary=",Dicitionary)

#set difference
A = input("enter a A value")
B = input("enter a B value")
set1 =set(A)
set2 =set(B)
difference = set1.difference(set2)
print("set difference=",difference)

#set symmetric difference
A = input("enter a A value")
B = input("enter a B value")
set1 =set(A)
set2 =set(B)
symmetricdifference = set1.symmetric_difference(set2)
print("set symmetric difference=",symmetricdifference)

#subset
a =(input("enter a A value"))
b =(input("enter a B value"))
set1 =set(a)
set2 =set(b)
subset =set1.issubset(set2)
print("set is a subset=",subset)

#Remove the all elements
Elements =input("Enter a elements value")
Elementsset =set(Elements)
Removethevalue =Elementsset.clear()
print("Remove the value=",Removethevalue)

#intersection
a =(input("enter a A value"))
b =(input("enter a B value"))
set1 =set(a)
set2 =set(b)
common =set1.intersection(set2)
print("intersection=",common)


#vowels
name =input("enter a names")
name_set =set(name)
vowels =('aeiou')
for name in name_set:
    count =0
    for ch in name.lower():
        if ch in vowels:
            count +=1
print("vowels of the number=",count)


#Find names Ku
number_names =["kurusamy","keerthana","Vasuki","Malathi","one","Two"]
result=[name for name in number_names if 'ku' in name]
if result:
        print("Number names containing 'ku':",result)
else:
        print("No number names contain 'ku'.")


#prime number
Numbers =int(input("enter a number"))
if Numbers >1:
        for i in range(2,int(Numbers**0.5)+1):
            if Numbers %i ==0:
                print(Numnbers,"It is not a prime number")
                break
            else:
                print("It is a prime number")
        else:
            print(Numbers,"It is not a prime number")

#perfect to set
perfect_number =set( )
division_sum =0
number =int(input("enter a number"))
for k in range(1,number+1):
    for i in range(1,number):
        if k % i==0:
            division_sum +=i
    if division_sum == k:
        perfect_number.add(k)
print("perfect number is=",perfect_number)


#even number
count =0
even =0
odd =0
Numbers ={1,2,3,4,5,6,7,8,9,0}
for i in Numbers:
    if i %2 ==0:
        even +=1
    else:
        odd +=1
print("Total numbers of even count is=",even)
print("Total numbers of odd count is=",odd)        

#frozenset
number =frozenset([1,2,5,4,3,8,1])
number.append("va")
print("Frozenset of the number=",number)

