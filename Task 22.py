#1
'''import os
os.makedirs("D:\Handling", exist_ok = True)
print("Folder created")
os.makedirs("D:\Handling\demo", exist_ok = True)
print("File created")

file = open("D:\Handling\demo.txt", "w")
file.write("Hello")
file.close()
print("file written")

file = open("D:\Handling\demo.txt", "r")
print(file.read())
print("file read")

file = open("D:\Handling\demo.txt", "a")
file.write("vasuki")
file.close()
print("file written")'''

#2
'''n = int(input("enter a number"))
file=open("D:\Handling\student.txt", "a")
for i in range(n): 
    name = input("enter a name")
    age = int(input("enter a age"))
    mobile = int(input("enter a mobile"))
    mail = input("enter a mail")
    file.write(f"\n{name} \n{mobile} \n{age} \n{mail}")
    file.close()
print("file written")'''

#3
'''file = open("D:\Handling\student.txt", "r")
for i in file:
    name,mobile,age,mail = i.strip()(",")
    print(f"name:{name},Mobile:{Mobile},Age:{Age},Mail:{Mail}")
    print()'''

#4
'''with open ("D:\Handling\student.txt","r") as f:
    count=sum(1 for i in f)
print(f"total number of students:{count}\n")'''

#5
'''with open ("D:\Handling\student.txt","r") as f:
    for line in f:
        name,mobile,age,mail = line.strip().split(",")
        if int(age) > 25:
            print(f"{age}")
print()'''

#6
with open("D:\Handling\student.txt","r") as f:
    for line in f:
        name,mobile,age,mail =line.strip().split(",")
        if name.lower().startswidth('a'):
            print(f"Name:{name}")
print()

                 
