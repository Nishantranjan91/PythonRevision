# a = [10,20,30,40,50]
# b = []
# for i in range(len(a)-1,-1,-1):
#     print(i)




# a = [10,20,30,40,50]
# b = []
# for i in range(len(a)-1,-1,-1):
#     print(a[i])




# a = [10,20,30,40,50]
# b = []
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])
# print(b)   




# a = [10,20,30,40,50]
# b = len(a)-1
# for i in range(len(a)//2):
#     a[i],a[b] = a[b],a[i]   
#     b = b-1
# print(a)    





# Reverse a List
# numbers = [10, 20, 30, 40, 50]





# Reverse a List Without Using reverse()
# numbers = [1, 2, 3, 4, 5]

# reversed_list = numbers[::-1]

# print(reversed_list)





# Reverse a List Using a For Loop
# numbers = [10, 20, 30, 40, 50]

# reversed_list = []

# for i in range(len(numbers) - 1, -1, -1):
#     reversed_list.append(numbers[i])

# print(reversed_list)





# Reverse a List Without Using Built-in Methods
numbers = [10, 20, 30, 40, 50, 60]

left = 0
right = len(numbers) - 1

while left < right:
    numbers[left], numbers[right] = numbers[right], numbers[left]

    left += 1
    right -= 1

print(numbers)