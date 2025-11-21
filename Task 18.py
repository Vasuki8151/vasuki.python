#1
a = (input("enter a name"))
b = (input("enter a b name"))
print("concatenate Two string=",a + b)

a = int(input("enter a value"))
b = int(input("enter a value"))
print("Multiply two num=", a * b)

a = input("enter a name")
b  = int(input("enter a b value"))
print("Numbers =", a * b)


#2
name = input("enter a name")
a = len(name)
print("length of name", a)

num = [ ]
count = int(input("enter a count numbers"))
for  i in range (count):
    value = int(input("enter a num"))
    num.append(value)
    c = len(num)
print("length of lisit =", c)

Dict ={ }
count = int(input("enter a how many pairs do you want"))
for c in range(count):
    key = input("enter a key value")
    value = input("enter a value")
    Dict[key] = value
    a = len(Dict)
print("length of dictionary=",a)

#3
class Birds:
    def __init__(self,name):
        print(f"My Birds name {name}")
    def make_sound(self):
        print("birds sound Koo")

class Parrot(Birds):
    def __init__(self,name):
        super().__init__("Myna")
        print(f"My parrot name {name}")
    def make_sound(self):
        super().make_sound()
        print("Parrot sound Kee kee")

class Sparrow(Parrot):
    def __init__(self,name):
        super().__init__("selvi")
        print(f"My Sparrow name {name}")
    def make_sound(self):
        super().make_sound()
        print("Sparrow sound lalala")

obj = Sparrow("Kuruvi")
obj.make_sound()
        
#4
class India:
    def __init__(self, name):
        print(f"country name {name}")
    def info (self, name,capital):
        print(f"country name {name} and country capital {capital}")
    def elem (self, name,capital,language):
        print(f"country name {name} and country capital {capital} and country language{language}")

class USA(India):
    def __init__(self, name):
        super().__init__("india")
        print(f"country name {name}")
    def info (self, name,capital):
        super().info("india","cheenai")
        print(f"country name {name} and country capital {capital}")
    def elem (self, name,capital,language):
        super().elem("india","chennai","Tamil")
        print(f"country name {name} and country capital {capital} and country language{language}")


class UK(USA):
    def __init__(self, name):
        super().__init__("usa")
        print(f"country name {name}")
    def info (self, name,capital):
        super().info("usa","Washigton")
        print(f"country name {name} and country capital {capital}")
    def elem (self, name,capital,language):
        super().elem("usa","Washigton","English")
        print(f"country name {name} and country capital {capital} and country language{language}")

    
        
obj = UK("uk")
obj.info("uk","united_kingdom")
obj.elem("uk","united_kingtom","english")

                     
 
