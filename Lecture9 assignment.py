# Single inheritance

class Car:
    color = "Black"
    @staticmethod
    def Start():
        print("Car started")
        
    @staticmethod    
    def Stop():
        print("Car stopped")

class ToyotaCar(Car):
    def __init__(self, name):
        self.name = name

Car1 = ToyotaCar("Fortuner")

print(Car1.name)
print(Car1.color)
print(Car1.Start())


# Multi level inheritance

class Car:
    @staticmethod
    def Start():
        print("Car started..")

    @staticmethod
    def Stop():
        print("Car Stopped...")

class ToyotaCar(Car):
    def __init__(self, brand):
        self.brand= brand

class Fortuner(ToyotaCar):
    def __init__(self, type):
        self.type= type

Car1 = Fortuner("Diesel")
print(Car1.type)
print(Car1.Start())

# Multiple inheritance

class A:
    varA= "Welcome to class A"

class B:
    varB = "Welcome to class B"

class C(A, B):
    varC = "Welcome to class C"

c1 = C()
print(c1.varA)
print(c1.varB)
print(c1.varC)


# Super method
class Car:
    def __init__(self,type):
        self.type = type

    @staticmethod
    def Start():
        print("Car started")

    @staticmethod
    def Stop():
        print("Car stopped")

class Toyota(Car):
    def __init__(self, name,type):
        self.name = name
        super().__init__(type)

car1= Toyota("prius", "Petrol")
print(car1.type)

# Polymor

class Complex:
    def __init__(self, real , img):
        self.real= real
        self.img= img

    def ShowNumber(self):
        print(self.real, "i + ", self.img, "j")

    def __add__(self, num2):
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return Complex(newReal, newImg)

num1 = Complex(1,3)
num1.ShowNumber()

num2= Complex(4,6)
num2.ShowNumber()

#num3 = num1.add(num2)
num3= num1+num2
num3.ShowNumber()

# Define a circle class to create a circle with radius r using the constructor, define area method, define perimeter method

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return (22/7)* self.radius ** 2
    
    def perimeter(Self):
        return 2* (22/7) * Self.radius
    
c1= Circle(21)
print(c1.area())
print(c1.perimeter())

# Defime Employee class with attibutes role, deparment, salary. class has showdetails method. Create an Engineer class that inherits
# properties from Employee class and has additonal attributes name and age

class Employee:
    def __init__(self, role, department, salary):
        self.role = role
        self.department = department
        self.salary= salary

    def ShowDetails(self):
        print("Role", self.role)
        print("Department", self.department)
        print("Salary", self.salary)
        
e1 = Employee("TL", "QA", "10,0000")
e1.ShowDetails()

class Engineer(Employee):
    def __init__(self, name, age):
       self.name = name
       self.age= age
       super().__init__("CA", "trainee", "30,000")

engg1= Engineer("ravi", 40)
