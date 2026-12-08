# a = [1,2,3,4,5]
# l = map(lambda x :x**2,a)
# print(list(l))




# a = [1,2,3,4,5,6]
# l = []
# for i in a:
#     if i%2 == 0:
#         l.append(i)
# print(l)        



#You have a list of numbers stored as strings. Convert all of them into integers using map().
# numbers = ["10", "20", "30", "40", "50"]

# result = list(map(int, numbers))

# print("Original List:", numbers)
# print("Converted List:", result)




# You have a list of product prices. Apply a 10% discount to every product using map() and a lambda function.
# prices = [1000, 2000, 3000, 4000, 5000]

# discounted_prices = list(map(lambda price: price * 0.90, prices))

# print("Original Prices:", prices)
# print("Discounted Prices:", discounted_prices)




# Find the Square of Numbers
# numbers = [1, 2, 3, 4, 5]

# def square(num):
#     return num * num

# result = map(square, numbers)

# print(list(result))




# Convert Strings into Uppercase
# names = ["rahul", "nishant", "rohit", "amit"]

# result = map(str.upper, names)

# print(list(result))





# Convert strings into integers
# numbers = ["10", "20", "30", "40", "50"]

# result = list(map(int, numbers))

# print(result)




# Calculate the square of each number
# numbers = [2, 3, 4, 5, 6]

# result = list(map(lambda x: x**2, numbers))

# print(result)




# Convert Celsius into Fahrenheit
# celsius = [0, 10, 20, 30, 40]

# fahrenheit = list(map(
#     lambda c: (c * 9/5) + 32,
#     celsius
# ))

# print(fahrenheit)





# Extract names from a list of dictionaries
# students = [
#     {"name": "Rahul", "marks": 85},
#     {"name": "Aman", "marks": 90},
#     {"name": "Priya", "marks": 95},
#     {"name": "Neha", "marks": 80}
# ]

# result = list(map(lambda x: x["name"], students))

# print(result) 




# Calculate the total marks of each student
# students = [
#     {"name": "Rahul", "marks": [80, 85, 90]},
#     {"name": "Aman", "marks": [70, 75, 80]},
#     {"name": "Priya", "marks": [90, 95, 85]}
# ]

# result = list(map(
#     lambda student: {
#         "name": student["name"],
#         "total": sum(student["marks"])
#     },
#     students
# ))

# print(result)



# Use map() with multiple lists
list1 = [10, 20, 30, 40, 50]

list2 = [1, 2, 3, 4, 5]

result = list(map(
    lambda x, y: x + y,
    list1,
    list2
))

print(result)