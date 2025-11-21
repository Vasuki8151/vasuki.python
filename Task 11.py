#key exists in dictionary
Dic ={ }
num =int(input("enter the number of pairs"))
for i in range(num):
        key =int(input("Enter a key "))
        value =input("enter the value")
        Dic[key] =value
print("Dictionadry is=",Dic)
key_check =int(input("Enter the key you want to check"))
if key_check in Dic:
        print("Key exists in the dictionary")
else:
        print("Key does not exists")

#Dictionaries using for loop
Dic ={ }
num =int(input("enter the number of pairs"))
for i in range(num):
        key =int(input("enter a key"))
        value =input("enter the value")
        Dic[key]=value
print("Dictionary is=",Dic)
for key,value in Dic:
        print("Dictionaries using for loop=", key, ":", value)

#square of keys
dic ={ }
for i in range(1,16):
    dic[i] =i**2
    print("square of keys=",dic)
            
#merge
Dict= { }
num =int(input("enter a num pairs"))
for i in range(num):
    key =int(input("enter a key"))
    value =input("enter a value")
    Dict[key] =value
Add ={1:"Apple",2:"Orange"}
Dict.update(Add)
print("merge two value=",Dict)

#sum
dict1 ={'a':10, 'b':20, 'c':30}
print("Sum(dict.value)=",sum(dict1.values()))
    
#Multiply
dict ={ }
num =int(input("enter a num pairs"))
for i in range(num):
    key =input("enter a key values")
    value =input("enter a values")
    dict[key] =value
print("A =",dict)
result =5
for i in dict:
    result *= i
    print("Multiply all the items=",result)


#Remove key
dict ={ }
num =int(input("enter a num pairs"))
for i in range(num):
    key =input("enter a key")
    value =input("enter a value")
    dict[key]=value
print("Dictionary values=",dict)
dict.pop('1')
print("Remove the keys=",dict)

#size of a dictionary
dict = { }
Num =int(input("enter a num pairs"))
for i in range( Num):
    key =input("enter a key")
    value =input("enter a value")
    dict[key]=value
print("dictionary of a value=",dict)
size =len(dict)
print("size of a dictionary=",size)

#default values
dict={ }
num =int(input("enter a num pairs"))
for i in range(num):
    key =input("enter a key")
    value =input("enter a values")
    dict[key]=value
print("dictionary is =",dict)
dict.setdefault(10,"Nill")
print("default values=",dict[10])

#new dictionary
dict={ }
num =int(input("enter a num pairs"))
for i in range(num):
    key =input("enter a key")
    value =input("enter a values")
    dict[key]=value
print("dictionary is =",dict)
keys =['name', 'mark']
for i in keys:
    new_dict= [i],":",dict[i]
    print("new dictionary=",new_dict)


#data types
dict={ }
num =int(input("enter a num pairs"))
for i in range(num):
    key =input("enter a key")
    value =input("enter a values")
    dict[key]=value
print("dictionary is =",dict)
c = (type(dict))
print("Type of the data=",c)
