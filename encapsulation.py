# class Animal:
#     name = "lion"
#     def speak(self):
#         print("hello I will roar")
# obj = Animal()

# obj.name = "Zebra"
# print(obj.name)



# class Animal:
#     name = "lion"
#     def speak(self):
#         print("hello I will roar")
# class Human(Animal):
#     def say(self):
#         print(f"hello my name is {super().name}")
# obj = Human()
# obj.say()                





# Bank Account
# class BankAccount:

#     def __init__(self, balance):
#         self.__balance = balance

#     def deposit(self, amount):
#         self.__balance += amount

#     def get_balance(self):
#         return self.__balance


# account = BankAccount(5000)

# account.deposit(2000)

# print("Balance:", account.get_balance())





# Student Details
class Student:

    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks!")

    def get_marks(self):
        return self.__marks


s1 = Student("Nishant", 85)

print("Name:", s1.name)
print("Marks:", s1.get_marks())

s1.set_marks(95)

print("Updated Marks:", s1.get_marks())