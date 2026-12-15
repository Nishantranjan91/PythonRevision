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
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(5000)

account.deposit(2000)

print("Balance:", account.get_balance())