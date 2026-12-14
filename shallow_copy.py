# a = [10,20,30,40,50]
# b = a.copy()
# b[2] = 3000
# print(a)
# print(b)



# Modifying the Original Nested List
import copy

original = [[10, 20], [30, 40]]

copied = copy.copy(original)

original[0][0] = 100

print("Original:", original)
print("Copied:", copied)