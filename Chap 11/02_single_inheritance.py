class Person():
    def __init__(self,name):
        self.name = name

class Employee(Person):
    def role(self):
        print(self.name,"is an employee.")

emp = Employee("Omkar")
print("Name:",emp.name)
emp.role()