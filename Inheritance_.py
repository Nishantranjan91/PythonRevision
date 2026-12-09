# class Animal: # parent class
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def info(self):
#         print(f"your name is {self.name} and your age is {self.age}")    





# class human(Animal): # child class
#     def __init__(self, name, age, number, group):
#         super().__init__(name, age)
#         self.number = number
#         self.group = group



# obj = Animal("Lion",12)
# obj2 = human("Nishant Ranjan",27,1234, "B+")
# obj2.info()
# class Robots(human):
#     def __init__(self, name, age, number, group):
#         super().__init__(name, age, number, group)
#         self.imei = self.imei



# # multiple inheritance
# class Animal:
#     name = "Lion"
# class Human:
#     name = "Nishant"
# class Robots(Human,Animal):
#     pass        


# hierarchical inheritance
# class Animal:
#     pass
# class Human(Animal):
#     pass
# class Robots(Animal):
#     pass






# Single Inheritance
# class Father:
#     def house(self):
#         print("Father has a house")


# class Son(Father):
#     def bike(self):
#         print("Son has a bike")


# obj = Son()

# obj.house()
# obj.bike()


# Multilevel Inheritance
# class Grandfather:
#     def land(self):
#         print("Grandfather has land")


# class Father(Grandfather):
#     def house(self):
#         print("Father has a house")


# class Son(Father):
#     def car(self):
#         print("Son has a car")


# obj = Son()

# obj.land()
# obj.house()
# obj.car()




# Hierarchical Inheritance
# class Animal:
#     def eat(self):
#         print("Animals can eat")


# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")


# class Cat(Animal):
#     def meow(self):
#         print("Cat is meowing")


# dog = Dog()
# cat = Cat()

# dog.eat()
# dog.bark()

# cat.eat()
# cat.meow()





# Intermediate – Inheritance with Constructor
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)


# class Student(Person):
#     def __init__(self, name, age, course):
#         super().__init__(name, age)
#         self.course = course

#     def show_course(self):
#         print("Course:", self.course)


# s1 = Student("Rahul", 22, "Python")

# s1.display()
# s1.show_course()




# Multiple Inheritance
class Father:
    def father_skill(self):
        print("Father knows driving")


class Mother:
    def mother_skill(self):
        print("Mother knows cooking")


class Child(Father, Mother):
    def child_skill(self):
        print("Child knows coding")


obj = Child()

obj.father_skill()
obj.mother_skill()
obj.child_skill()