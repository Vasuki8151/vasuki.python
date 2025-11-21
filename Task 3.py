#Temp
Temp =int (input("Enter the Temperature"))
if Temp<0:
    print("Freezing weather")
elif Temp<0 and  Temp<10:
    print("Very Cold Weather")
elif Temp<10 and Temp<20:
    print("Normal in Temp")
elif Temp<30 and Temp<40:
    print("Hot")
elif Temp>40 and Temp>=40:
    print("Very Hot")
else:
    print("Very Very Hot")

#Equailaterial
a =int(input("Enter the Num"))
b =int(input("Enter the Num"))
c =int(input("Enter the Num"))
if a == b == c:
    print("Equailateral")
elif a == b or a == b or c ==a:
    print("Isoscence")
else:
    print("Scalene")

#operator
a =int(input("Enter the Values"))
b =int(input("Enter the Values"))
op =input("Enter the operator(+, -, *, /)")
if op == '+':
    print("sum=:",a+b)
elif op == '-':
    print("Sub=",a-b)
elif op == '*':
    print("Multiplication=",a*b)
elif op == '/':
    print("Division=",a/b)
else:
    print("Invalid operator")

      
#Nested if
username = input("Enter the username")
Emailid =input("Enter the Emailid")
if username==username:
    print("Username is vaild")
    if Emailid==Emailid:
        print("Emailid is valid")
    else:
        print("Emailid is Invalid")
else:
    print("Username is Invalid")


#Semster
year =int(input("Enter the year(1-3)"))
semster =int(input("Enter the semster(1-6)"))
if year==1 and semster==1:
    print("subject=Tamil,English,Electroics,Lab,Materialscience")
elif year==1 and semster==2:
    print("subject=TamilEnglish,Digitalelectronics,ModelPhysics,Lab2")
elif year==2 and semster==3:
    print("subject=Lab3,MP1,statics,Communication,SS1")
elif year==2 and semster==4:
    print("subject=Lb4,MP2,SS2,Mathmaticalphysics")
elif year==3 and semster==5:
    print("subject=EMD,Maths,Ruraldevelopment,English")
elif year==3 and semster==6:
    print("subject=EMD2,Project,Lab6,Electroincs2")
else:
    print("It's Not valid subject")

#Marks
marks =int(input("Enter the total marks"))
marks =int(input("Enter the Aptitute marks"))
marks =int(input("Enter the GP marks"))
if marks < 390 and marks < 400:
    print("salary=",30000)
elif 380 > marks < 390 and Aptitude >=85:
    print("salary=",28000)
elif 370 > marks <=380 and GD >=90:
    print("salary=",25000)
else:
    print("salary=",Withoutsalary)

#Discount
Quantity =int(input("Enter the Quantity Values"))
Cost_per_item = 100
Totalcost = Quantity *Cost_per_item
if Quantity > 1000:
    print("Discount of 10Percentage")
else:
    print("It's Not Discount")
    print("Total Cost=",Totalcost)


#Salary
salary=int(input("Enter the salary"))
year=int(input("Enter the year"))
bonusamount = salary * 0.05
netamount = salary + bonusamount
if year > 5:
         print("You get bonus 5 percentage")
else:
    print("Without Bonus")
    print("Amount=",netamount)
    

#Class attend
classesattended =int(input("Enter the classesattended"))
classesheld =int(input("Enter the classsesheld"))
requriedpercentage = 75
percentage = (classesattended / classesheld)*100
percentage = ("percentage=",percentage)
if classesattended <= requriedpercentage:
    print("Not the allowed to sit in exam")
else:
    print("allowed to sit in exam")


#Length
length =int(input("Enter the length Values"))
breath =int(input("Enter the breath Values"))
if length == breath:
    print("It's the square")
else:
    print("It's the not square")
