# a = [12,34,98,76,49,30,490,23,21,99]
# for j in range(len(a)-1):
#     for i in range(len(a)-1):
#         if a[i]>a[i+1]:
#             a[i],a[i+1] = a[i+1],a[i]
# print(a)            





# a = [12,34,98,76,49,30,490,23,21,99]
# for j in range(len(a)-1):
#     for i in range(len(a)-1-j):
#         if a[i]>a[i+1]:
#             a[i],a[i+1] = a[i+1],a[i]
# print(a)   




# Deep copy of a nested list
# import copy

# original = [[1, 2], [3, 4]]

# copied = copy.deepcopy(original)

# original[0][0] = 100

# print("Original list:", original)
# print("Copied list:", copied)





# Bubble Sort in Ascending Order

def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


numbers = [64, 34, 25, 12, 22, 11, 90]

print("Original List:", numbers)

sorted_list = bubble_sort(numbers)

print("Sorted List:", sorted_list)

