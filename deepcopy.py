# import copy
# a = [10,20,30,40]

# b = copy.deepcopy(a)

# b[0]=100

# print(a)
# print(b)




# import copy
# a = [10,20,30,40]

# b = copy.deepcopy(a)

# a[0]=100

# print(a)
# print(b)





# import copy
# d = [100,200,300,400,500,600]

# b = copy.deepcopy(d)

# d[0]=100

# print(d)
# print(b)




# Deep Copy of a Nested List
# import copy

# original = [10, 20, [30, 40]]

# copied = copy.deepcopy(original)

# copied[2][0] = 100

# print("Original List:", original)
# print("Copied List:", copied)




# Deep Copy of a Dictionary
# import copy

# student = {
#     "name": "Rahul",
#     "marks": {
#         "Python": 85,
#         "Java": 90
#     }
# }

# new_student = copy.deepcopy(student)

# new_student["marks"]["Python"] = 100

# print("Original:", student)
# print("Copied:", new_student)





# Deep Copy of a List Containing Dictionaries
# import copy

# employees = [
#     {"name": "Amit", "salary": 30000},
#     {"name": "Neha", "salary": 40000},
#     {"name": "Ravi", "salary": 50000}
# ]

# new_employees = copy.deepcopy(employees)

# new_employees[0]["salary"] = 60000

# print("Original Employees:")
# print(employees)

# print("\nUpdated Employees:")
# print(new_employees)





# Deep Copy of Custom Objects
# import copy

# class Address:
#     def __init__(self, city):
#         self.city = city


# class Student:
#     def __init__(self, name, address):
#         self.name = name
#         self.address = address


# address1 = Address("Patna")

# student1 = Student("Nishant", address1)

# student2 = copy.deepcopy(student1)

# student2.address.city = "Bengaluru"

# print("Original Student:")
# print(student1.name, student1.address.city)

# print("Copied Student:")
# print(student2.name, student2.address.city)





# Deep Copy with Shared Nested Objects
# import copy

# shared_list = [10, 20, 30]

# original = {
#     "first": shared_list,
#     "second": shared_list
# }

# copied = copy.deepcopy(original)

# print("Original references:")
# print(original["first"] is original["second"])

# print("\nCopied references:")
# print(copied["first"] is copied["second"])

# print("\nOriginal and copied:")
# print(original["first"] is copied["first"])

# copied["first"][0] = 999
 
# print("\nOriginal:", original)
# print("Copied:", copied)