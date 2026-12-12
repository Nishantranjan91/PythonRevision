# class Students:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     def __str__(self):
#         return  f"{self.name} is your name and your marks are {self.marks}"    
# obj = Students("Nishant Ranjan",27)
# print(obj)        

# class Shopping:
#     def __init__(self,items):
#         self.items = items
#     def __len__(self):
#         return len(self.items)
# obj = Shopping(['apple',"milk","bread"])    
# obj2 = Shopping(["apple","banana"])    
# print(len(obj))
# print(len(obj2))

# class Numbers:
#     def __init__(self,number):
#         self.number = number
#     def __add__(self,custom):
#         return self.number + custom.number   
   

# obj1 = Numbers(12)
# obj2 = Numbers(34)   
# print(obj1 + obj2)         
        



# class Numbers:
#     def __init__(self, number):
#         self.number = number

#     def __sub__(self, other):
#         return self.number - other.number


# obj1 = Numbers(50)
# obj2 = Numbers(20)

# print(obj1 - obj2)




# Create a Student class that stores a student's name and age and displays the details.
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def __str__(self):
#         return f"Name: {self.name}, Age: {self.age}"


# s1 = Student("Nishant", 22)

# print(s1)




# Create a ShoppingCart class that returns the total number of items in the cart
# class ShoppingCart:
#     def __init__(self, items):
#         self.items = items

#     def __len__(self):
#         return len(self.items)


# cart = ShoppingCart(["Laptop", "Mouse", "Keyboard"])

# print(len(cart))




# Create a Book class. When two book objects are added using +, their prices should be added.
# class Book:
#     def __init__(self, price):
#         self.price = price

#     def __add__(self, other):
#         return self.price + other.price


# b1 = Book(500)
# b2 = Book(300)

# print(b1 + b2)




# Create an Employee class. Compare two employees based on their salaries.
# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def __eq__(self, other):
#         return self.salary == other.salary


# e1 = Employee("Rahul", 30000)
# e2 = Employee("Nishant", 30000)
# e3 = Employee("Amit", 40000)

# print(e1 == e2)
# print(e1 == e3)





# Create a custom class that behaves like a Python dictionary. You should be able to access and update values using square brackets.
# class MyDictionary:
#     def __init__(self):
#         self.data = {}

#     def __getitem__(self, key):
#         return self.data[key]

#     def __setitem__(self, key, value):
#         self.data[key] = value


# d = MyDictionary()

# d["name"] = "Nishant"
# d["age"] = 22

# print(d["name"])
# print(d["age"])





# Create a Calculator class that behaves like a function. You should be able to call its object directly and perform calculations.
class Calculator:
    def __init__(self, operation):
        self.operation = operation

    def __call__(self, a, b):
        if self.operation == "add":
            return a + b

        elif self.operation == "multiply":
            return a * b

        elif self.operation == "subtract":
            return a - b

    def __str__(self):
        return f"Calculator operation: {self.operation}"


add = Calculator("add")
multiply = Calculator("multiply")

print(add(10, 20))
print(multiply(10, 20))

print(add) 