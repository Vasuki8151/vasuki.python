#concatenate
a ="Hello"
b ="Vasuki"
c =a+b
print(c)

#Squence Chr
A ="Vasuki"
if ("V" in A):
    print("True")
else:
    print("False")
    

#Whitespace
a ="    Hello  Vasuki    "
print(a.strip())

#Lower case
Name=input("Enter the name")
print("lower case=",Name.lower())

#Reverse Num
a =(input("Enter the Name"))
b =a[::-1]
print(b)

#Replace
a=("Traning program traning and placement consultancy")
b= a.replace(" ","_")
print(b)


#middle character
a ="python123"
print(a[2:5])


#first (a) last Capital
a ="Vasuki"
print(a[0].upper() + a[1:-1] + a[-1].upper())

#length
Name =input("Enter a name")
print("Length=",len(Name))

#Repetition
Text="I am G.Vasuki,I am from Madurai"
print(Text.count("am"))

#count
name ="Tranining and placement is consultancy"
print(name.count(" "))


#Replace
Text ="The quick brown fox jumps over the lazy fog"
print(Text.replace("f","d"))


#count vowels
Name =input("enter a name")
count =0
vowels ="aeiou"
for ch in Name:
    if ch in vowels:
        count+=1
print("vowels=",count)


#Whitespace
name = "    "
if name.isspace():
    print("It is the whitespace")
else:
    print("It is not the whitespace")
    

#Remove all digit
Name =["Vasuki"]
Name.pop()
print(Name)

