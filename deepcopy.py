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
import copy

original = [10, 20, [30, 40]]

copied = copy.deepcopy(original)

copied[2][0] = 100

print("Original List:", original)
print("Copied List:", copied)