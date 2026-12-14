# a = [10,20,30,40,50]
# b = a.copy()
# b[2] = 3000
# print(a)
# print(b)



# Modifying the Original Nested List
# import copy

# original = [[10, 20], [30, 40]]

# copied = copy.copy(original)

# original[0][0] = 100

# print("Original:", original)
# print("Copied:", copied)





# Modifying the Copied Nested List
# import copy

# original = [[1, 2], [3, 4]]

# copied = copy.copy(original)

# copied[1].append(5)

# print("Original:", original)
# print("Copied:", copied)





# Adding a New Element to the Outer List
# import copy

# original = [[10, 20], [30, 40]]

# copied = copy.copy(original)

# copied.append([50, 60])

# print("Original:", original)
# print("Copied:", copied)





# Shallow Copy with Nested Dictionaries
# import copy

# original = {
#     "name": "Nishant",
#     "marks": {
#         "Python": 85,
#         "Java": 90
#     }
# }

# copied = copy.copy(original)

# copied["marks"]["Python"] = 95

# copied["name"] = "Rahul"

# print("Original:", original)
# print("Copied:", copied)





# Shallow Copy with a List of Dictionaries
import copy

original = [
    {"id": 1, "skills": ["Python", "SQL"]},
    {"id": 2, "skills": ["Java", "C++"]}
]

copied = copy.copy(original)

copied[0]["skills"].append("Machine Learning")

copied[1]["id"] = 200

copied.append({"id": 3, "skills": ["HTML"]})

print("Original:", original)
print("Copied:", copied)