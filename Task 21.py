#1
try:
    a = int(input("enter a A value"))
    b = int(input("enter a B value"))
    c = a / b
    print("Division value is", c)
except ValueError:
    print("Please Give Valid Input")
except ZeroDivisionError :
    print("Please Given Non zero Values")
finally:
    print("divison completed")
    
    
#2
try:
    a = int(input("enter a A number"))
    b = int(input("enter a B number"))
    c = a + b
    print("Add numbers is", c)
except ValueError:
    print("It's wrong Please Give Valid Input")
finally:
    print("Addition completed")

#3
try:
    value =input("enter a value")
    if not value.isdigit():
        raise ValueError("It is not valid")
    else:
        print("value is=", int(value))
except Exception as e:
    print(e)
    
#4
try:
    A = input("enter a A number")
    B = input("enter a B number")
    if not A.isdigit():
        raise TypeError("It's not vaild")
    else:
        print("value is=", int(value))
except Exception as e:
    print(e)

#5
try:
    value = [1,2,3,4,5]
    a = int(input("enter a value list have 1-5"))
    if a in value :
            raise ValueError("It's valid" ,a)
    else:
        print("Invaild")
except Exception as e:
    print(e)        
    
            
#6
import calc
def add (a, b):
    return a + b
try:
    a = int(input("Enter a A value"))
    b = int(input("Enter a B value"))
    print("Add numbers",a + b)
except ValueError:
    print("It's wrong Please Give Valid Input")


from datetime import datetime as d,timedelta
x = d.now()
y = x - timedelta(days = 1)
z = x + timedelta(days = 1)
print("yesterday", y)
print("today", x)
print("tommorrow", z)







