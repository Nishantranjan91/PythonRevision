# a = [12,13,14,15,16,17,14,23,24,25,36,78,90]

# for i in range(len(a)):
#     if a[i] < a[i+1]:
#         continue
#     else:
#         print("your list is not sorted.")
#         break
# else:
#     print("your list is sorted")     





# b = [12,13,14,15,16,17,14,23,24,25,36,78,90,100,200]

# for i in range(len(b)):
#     if b[i] < b[i+1]:
#         continue
#     else:
#         print("your list is not sorted.")
#         break
# else:
#     print("your list is sorted") 




# Sort numbers in ascending order
# numbers = [45, 12, 89, 23, 5, 67]

# numbers.sort()

# print(numbers)





# Sort numbers in descending order
# numbers = [10, 50, 20, 80, 30, 60]

# numbers.sort(reverse=True)

# print(numbers)




# Sort strings alphabetically
# names = ["Rahul", "Amit", "Nishant", "Priya", "Deepak"]

# names.sort()

# print(names)





# Sort list of tuples
students = [
    ("Rahul", 85),
    ("Amit", 92),
    ("Nishant", 78),
    ("Priya", 95),
    ("Deepak", 88)
]

students.sort(key=lambda x: x[1])

print(students)