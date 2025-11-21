#key in dictionary
def elements(**a):
    for key,value in a.items():
        print("key in dictionary=",key)
name =input("enter a name")
age =int(input("enter a age"))
place =input("enter a place")
elements(name=name,age=age,place=place)

#value in Dictionary
def elements(**a):
    for key,value in a.items():
        print("value in dictionary=",value)
name =input("enter a name")
age =input("enter a age")
place =input("enter a place")
elements(name=name,age=age,place=place)

#sum arbitary argument
def elements(*a):
    print("sum arbitary =",sum(a))
A =int(input("enter a  A value"))
B =int(input("enter a B value"))
elements(A,B)

#Even number
Even =0
def elements(*a):
    for i in range(100):
        Even +=1
        print("Even numbers=",Even)
elements(Num)          

#perfect key
def elements(*a):
    for num in a:
        if num >1:
            sum_division=0
            for i in range(1,num):
                if num %i==0:
                    sum_division +=i
            if sum_division ==num:
                print(num, "it is a perfect number")
            else:
                print("it's not perfect numbrer")
        else:
            print("It is not perfect number")

elements(6,5,36,28,19)



#Remove last key
def elements (**a):
    print("Dictionary is=",a)
    if a:
        a.popitem()
        print("Remove_the_key=",a)
elements(a=10,b=20,c=50)

#simple calculator
def addition(a,b):
    c =a + b
    print("adddition of elements=",c)
    return c
def substraction(a,b):
    c =a -b
    print("substraction of elements=",c)
    return c
def multiplication(a,b):
    c =a * b
    print("Multiplication of elements=",c)
    return c
a =int(input("enter a A value"))
b =int(input("enter a B value"))

x =addition(a,b)
y =substraction(a,b)
multiplication(x,y)

#palindrome
def elements(name):
    b = name[::-1]
    if name == b:
        print("It,s palindrome")
    else:
        print("It's not palindrome")
name =input("enter a name")        
elements(name)

#Vowels ,special character
def elements(text):
    numbers =0
    special_character=0
    vowels =('aeiou')
    for ch in text:
        if ch.isdigit:
            numbers+=1
        elif not ch.isalpha( ) and not ch.isspace( ):
            special_character +=1
            return numbers,special_character

text =input("enter a value")
num_count,special_count =count__numbersand_special_character(text)
print("Vowels in data=",num_count)
print("Special_character=",special_count)

    
