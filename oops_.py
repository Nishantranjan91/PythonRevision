# A class is a blueprint, and an object is an instance of that class.
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)

# s1 = Student("Nishant", 21)
# s1.display()



# Encapsulation means combining data and methods in a class and controlling access to the data.
# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance

#     def deposit(self, amount):
#         self.__balance += amount

#     def show_balance(self):
#         print("Balance:", self.__balance)

# account = BankAccount(1000)
# account.deposit(500)
# account.show_balance()




# Inheritance allows one class to acquire the properties and methods of another class.
# class Animal:
#     def eat(self):
#         print("Animal is eating")

# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")

# d = Dog()
# d.eat()
# d.bark()




# class Animal:
# class Animal:
#     def eat(self):
#         print("Animal is eating")

# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")

# d = Dog()
# d.eat()
# d.bark()



# Abstraction means hiding implementation details and exposing only the essential functionality.
# from abc import ABC, abstractmethod

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

# class Rectangle(Shape):
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width

#     def area(self):
#         return self.length * self.width

# r = Rectangle(5, 3)
# print("Area:", r.area())



# Class and Object
# Creating a class
# class Car:
#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color

#     def display(self):
#         print("Brand:", self.brand)
#         print("Color:", self.color)


# # Creating objects
# car1 = Car("BMW", "Black")
# car2 = Car("Audi", "White")

# car1.display()
# car2.display()




# Inheritance
# class Animal:
#     def eat(self):
#         print("Animal is eating")


# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")


# # Creating object
# d = Dog()

# d.eat()
# d.bark()





# Polymorphism
# class Dog:
#     def sound(self):
#         print("Dog barks")


# class Cat:
#     def sound(self):
#         print("Cat meows")


# class Cow:
#     def sound(self):
#         print("Cow moos")


# # Creating objects
# animals = [Dog(), Cat(), Cow()]

# for animal in animals:
#     animal.sound()




# Encapsulation
# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance

#     def deposit(self, amount):
#         self.__balance += amount

#     def show_balance(self):
#         print("Balance:", self.__balance)


# # Creating object
# account = BankAccount(5000)

# account.deposit(2000)
# account.show_balance()




# Abstraction
from abc import ABC, abstractmethod


class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass


class Car(Vehicle):

    def start(self):
        print("Car starts with a key")


class Bike(Vehicle):

    def start(self):
        print("Bike starts with a button")


# Creating objects
car = Car()
bike = Bike()

car.start()
bike.start()