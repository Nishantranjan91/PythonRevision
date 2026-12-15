# a = [10,20,30,40,50,]

# for i in range(len(a)-1):
#     a[i],a[i+1] = a[i+1], a[i]
# print(a)    


# left rotation by 2
# arr = [1, 2, 3, 4, 5]

# n = 2

# result = arr[n:] + arr[:n]

# print(result)




# Using a List
# arr = [1, 2, 3, 4, 5]

# first = arr[0]

# for i in range(len(arr) - 1):
#     arr[i] = arr[i + 1]

# arr[-1] = first

# print(arr)




# Using Slicing
arr = [10, 20, 30, 40, 50]

arr = arr[1:] + arr[:1]

print(arr)