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

# def bubble_sort(arr):
#     n = len(arr)

#     for i in range(n):
#         for j in range(0, n - i - 1):
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]

#     return arr


# numbers = [64, 34, 25, 12, 22, 11, 90]

# print("Original List:", numbers)

# sorted_list = bubble_sort(numbers)

# print("Sorted List:", sorted_list)





# Optimized Bubble Sort

# def bubble_sort(arr, order="ascending"):

#     n = len(arr)
#     comparisons = 0
#     swaps = 0
#     passes = 0

#     for i in range(n - 1):

#         swapped = False
#         passes += 1

#         for j in range(n - i - 1):

#             comparisons += 1

#             if order == "ascending":
#                 condition = arr[j] > arr[j + 1]
#             else:
#                 condition = arr[j] < arr[j + 1]

#             if condition:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
#                 swaps += 1
#                 swapped = True

#         if not swapped:
#             break

#     print("\nSorted List:", arr)
#     print("Total Comparisons:", comparisons)
#     print("Total Swaps:", swaps)
#     print("Total Passes:", passes)

#     return arr


# numbers = [45, 12, 89, 33, 7, 56, 21]

# print("Original List:", numbers)

# print("\n--- Ascending Order ---")
# bubble_sort(numbers.copy(), "ascending")

# print("\n--- Descending Order ---")
# bubble_sort(numbers.copy(), "descending")





# 