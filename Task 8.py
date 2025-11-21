#length
name =input("Enter a name")
print("Name=",len(name))


#Uppercase
name =input("Enter a name")
print("Name=",name.upper())


#Lowercase
name =input("Enter a name")
print("Lowercase=",name.lower())


#Count
Text = input("Enter a Text")
print(Text.count("to"))


#Starts
Name ="Asika"
if Name.startswith("A"):
    print("It's startwith A")
else:
    print("It's not startwith A")


#End
Text ="I am writing"
if Text.endswith("ing"):
    print("It's endswith ing")
else:
    print("It's not endswith ing")


#Replace
Text =("Enter a Text")
print("Replace=",Text.replace(" ","-"))


#Index
name =input("Enter a  name)
print(name.index("a"))


#Alaphets
Text =input("Enter a text")
if Text.isalpha():
    print("It's the alphates")
else:
    print("It's not alphates")


#Reverse
Name ="Vasuki"
for i in range(1):
    print(a)


#append
Number =[]
count=int(input("Enter How many numbers want"))
for c in range(count):
    vals =input("Enter a vals")
    Number.append(vals)
    print(Number)


#Fruits
Fruits =["Apple","Orange","Banana"]
for i in Fruits:
    print(i)


#Add
Num =[1,2,3]
for i in [4,5,6]:
    Num.append(i)
print(Num)


#cites
Cites =["paramakudi","Ramnad","Salem","karur","madurai"]
Cites.remove("Salem")
print(Cites)


#Delete
Elements =["Green","Red","Block","Yellow"]
Elements.pop(1)
print(Elements)


#Subject
name=[]
count =int(input("enter how many number is want"))
for c in range(count):
    subject =input("enter a subject")
    name.append(subject)
    print(name)


#Remove
Items =["Apple","Viji","Vasuki","Baby","Keerthana"]
Items.pop(3)
print(Items)


#Add number
num =[]
for i in range(1,11):
    num.append(i)
    print(num)


#Even
num =[1,2,3,4,5,6,7,8,9,10]
for i in num[:]:
    if i %2==0:
        num.remove(i)
        print(num)
    
#stop
names=[]
for i in range(1):
    name =input("Enter a name (or 'stop' to end):")
    if name.upper()=="stop":
        break
    names.append(name)
print(names)
