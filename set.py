# a = {}
# print(type(a))



# a = {10,20,30}
# print(type(a))



# hash value of a char
# print(hash("nisha"))



# hash value of a number:
# print(hash(1999))



# hash map:
# a = {10,20,30,40,50}
# print(a)

 

# it can not have duplicate values 
# a = {10,10,10,20,20,20,20,30,30,30,30,40,40,40,40,50,50,50}
# print(a)



# it dont have any indexing:
# a = {11,12,13,15,16}
# print(a[1])


# set constructor:
# a = [1,3,3,44,49,34,567,99]
# s = set(a)
# print(s)




# Find common elements between two lists using Set
students_class_A = ["Rahul", "Amit", "Nishant", "Priya", "Rohit"]

students_class_B = ["Amit", "Priya", "Karan", "Nishant", "Sneha"]

# Convert lists into sets
set_A = set(students_class_A)
set_B = set(students_class_B)

# Find common students
common_students = set_A.intersection(set_B)

print("Class A:", set_A)
print("Class B:", set_B)
print("Common Students:", common_students)