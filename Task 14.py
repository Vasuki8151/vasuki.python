#Multiple
Multiple =lambda x,y:x * y
print("Multiple is=",Multiple(2,5))

#length
numbers = [2,6,8,9,5,3]
length = len(numbers)
print("length of the six=",length)


#Math function
import math
numbers = [1,2,3,4,5]
x = 5
for num in numbers:
    num +=1
a = num * x
print("math function=", a)

#palindrome
def palindrome(name):
    b = name[::-1]
    if b == name:
        print("It's the palindrome")
        return
    else:
        print("It,s not palindrome")
name = (input("enter a name"))
palindrome(name)

#Max numbers
def Maximum(Number):
    c = max(Number)
    print("Maximum number=",c)
    return
Number = (1,3,9,5,6,1)
Maximum(Number)
    
