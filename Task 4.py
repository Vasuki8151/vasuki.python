for i in range(1,11):
    print(i)

#Sum
sum = 0
for i in range(0,11):
    sum +=i
print(sum)


sum =0
n =int(input("Enter the Number"))
for i in range(n+1):
    sum +=i
print(sum)
    

#Average
s =0
for i in range(1,11):
    s +=i
    print(i)
    average =s/10
print("s=",s)
print("average=",average)


#Square
for i in range(1, 11):
    print("sum",i**3)

#Multiplication
num =int(input("Enter the num"))
for i in range(1, 10):
    print(num,"x",i,"=",num * i)

#Factorial
Fact = 0
n =int(input("Enter the num"))
for i in range(n+1):
    Fact +=i
    print("Fact=",Fact)

#Harmonic Num
n =int(input("Enter the num"))
sum =0
for i in range(n+1):
    print(f"1/{i}"," ")
    sum +=i
print("Harmonic num=",sum)


#Multiple 7 and Division 9
for i in range(1,101):
    if i%7==0 and i%5==0:
        print("Num=",i)

#Even
count =0
n =int(input("Enter the num"))
even =0
odd =0
for i in range(n+1):
    if i%2 ==0:
        even +=1
    else:
        odd +=1
        count +=1
print("Even=",even)
print("Odd=",odd)

#Division 9
sum =0
for i in range(100,201):
    if i%9 ==0:
        sum +=i
        print(i)
print("Integer=",sum)

#Fizz
for i in range(1, 51):
    if i%3 ==0:
        print("fizz")
    elif i%5 ==0:
        print("Buzz")
    elif i%3==0 and i%5==0:
        print("FizzBuzz")
    else:
        print("Not Valid")


    


