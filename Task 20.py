#1
class Student:
    def __init__(self,name):
        self.__name = name
        self.__grades = [ ]
    def add_grade(self, grade):
        self.__grades.append(grade)
    def get_average(self):
        if len(self.__grades) == 0:
            return 0
        return sum(self.__grades)/len(self.__grades)
    def get_name(self):
        return self.__name

student = Student("Alice")
student.add_grade(85)
student.add_grade(90)

print(student.get_average())
print(student.get_name())

#2
class Emplyee:
    def __init__(self,name):
        self.__name = name
        self.__salary = [ ]
    def set_salary(self,amount):
        if amount < 0:
            print("Invalid salary")
        else:
            self.__salary = amount
    def get_salary(self):
        return self.__salary
    def get_name(self):
        return self.__name

emp = Emplyee("Bob")
emp.set_salary(5000)
print(emp.get_salary())
emp.set_salary(-100)
print(emp.get_name())
