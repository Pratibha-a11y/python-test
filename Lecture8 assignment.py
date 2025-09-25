# # Create sutdent class that takes name & marks of 3 subjects as arguments in constructor. Then create a method to print the avg.
# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def get_avg(self):
#         sum = 0
#         for value in self.marks:
#             sum+= value
#         print("Hi", self.name, "your avg score is ", sum/3)

# s1 = Student("Ram", [89,78,90])
# s1.get_avg()            

# Create account class with 2 attributes balance and account num, Create method for debit, credit and printing the blanace

class Account:
    def __init__(self, balance, accNum):
        self.balance = balance
        self.accNum= accNum

    def Debit(self, amount):
        self.balance=- amount
        print("Rs.", amount, "was debited")
        print("Total balance:", self.balance())
    
    def Credit(self, amount):
        self.balance+= amount
        print("Rs.", amount, "was credited")
        print("Total balance:", self.balance())

    def get_balance(self):
        return self.balance

accNum1= Account(10000, 12345)
accNum1.debit(1000)
accNum1.Credit(500)