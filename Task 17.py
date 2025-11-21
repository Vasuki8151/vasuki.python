#1
class person:
    def __init__(self, name, email, mobile, address):
        self.name = name
        self.mail = email
        self.mobile = mobile
        self.address = address
    def info(self):
        print(f"name: {self.name}")
        print(f"mail: {self.mail}")
        print(f"mobile: {self.mobile}")
        print(f"address: {self.address}")

class education(person):
    def __init__(self, name, email, mobile, adddress, marks):
        super().__init__(name, email, mobile, adddress)
        self.marks = marks
        self.total = sum(self.marks.values())
        self.avg = self.total/4
        
    def info(self):
        super().info()
        print(f"marks: {self.marks}")
        print(f"total: {self.total}")
        print(f"avg: {self.avg}")

obj = education("vasuki","vasuki@gmail.com","6379","Paramakudi",{"Tamil":89, "English":65, "Maths":55, "science":76})
obj.info()

#2
class education(person):
    def __init__(self, name, email, mobile, adddress, marks):
        super().__init__(name, email, mobile, adddress)
        self.marks = marks
        self.total = sum(self.marks.values())
        self.avg = self.total/4
        
    def info(self):
        super().info()
        print(f"marks: {self.marks}")
        print(f"total: {self.total}")
        print(f"avg: {self.avg}")
 
class Bank(education):
    def __init__(self, name, email, mobile, adddress, marks, acc, branch_name, bank_name, ifsc, balance):
        super().__init__(name, email, mobile, adddress, marks)
        self.acc = acc
        self.branch_name = branch_name
        self.bank_name = bank_name
        self.ifsc = ifsc
        self.balance = balance

    def info(self):
        super().info()
        print(f"acc: {self.acc}")
        print(f"branch_name: {self.branch_name}")
        print(f"bank_name: {self.bank_name}")
        print(f"ifsc: {self.ifsc}")
        print(f"balance: {self.balance}")
        
        
obj = Bank("vasuki","vasuki@gmail.com","6379","Paramakudi",{"Tamil":89, "English":65, "Maths":55, "science":76},"8956","PMK","Indian","IdI677","400")
obj.info()

#3
class school:
    def __init__(self, name, mail, mobile, address):
        self.name = name
        self.mail = mail
        self.mobile = mobile
        self.address = address
    def info(self):
        print(f"name is: {self.name}")
        print(f"mail is:{self.mail}")
        print(f"mobile is: {self.mobile}")
        print(f"address is: {self.address}")

class staff(school):
    def __init__(self, name, mail, mobile, address, dept):
        super().__init__(name, mail, mobile, address)
        self.dept = dept
    def info(self):
        super().info()
        print(f"dept is: {self.dept}")

class student(school):
    def __init__(self, name, mail, mobile, address, dept):
        super().__init__(name, mail, mobile, address)
        self.dept = dept
    def info(self):
        super().info()
        print(f"dept is: {self.dept}")

user = input("enter is student or staff").strip().lower()

if user == "student":
    a =student("vasuki", "vasuki@gmail.com", "6379", "PMK", "physics")
    a.info()
elif user == "staff":
    b =staff("santhi", "santhi@gmail.com", "789034", "Madurai", "Physics")
    b.info()

else:
    print("It's not found")


