# a = [10,20,30,40]
# b = a.pop(1)
# print(b)




# Using pop() with an index
# fruits = ["apple", "banana", "mango", "orange"]

# removed = fruits.pop(1)

# print("Removed item:", removed)
# print("Updated list:", fruits)




# Using pop() without an index
# numbers = [10, 20, 30, 40, 50]

# removed = numbers.pop()

# print("Removed number:", removed)
# print("Updated list:", numbers)




#Using pop() without an index

# fruits = ["Apple", "Banana", "Mango", "Orange"]

# removed_item = fruits.pop()

# print("Removed Item:", removed_item)
# print("Updated List:", fruits)




# Using pop() with an index

# numbers = [10, 20, 30, 40, 50]

# removed_item = numbers.pop(2)

# print("Removed Item:", removed_item)
# print("Updated List:", numbers)




# Remove the second-highest element
# numbers = [10, 50, 30, 80, 20, 60]

# # Sort the list in descending order
# numbers.sort(reverse=True)

# print("Sorted list:", numbers)

# # Remove the second-highest number
# removed = numbers.pop(1)

# print("Removed element:", removed)
# print("Updated list:", numbers)




# Remove duplicate elements using pop()
numbers = [10, 20, 30, 20, 40, 10, 50, 30]

i = 0

while i < len(numbers):

    j = i + 1

    while j < len(numbers):

        if numbers[i] == numbers[j]:

            removed = numbers.pop(j)

            print("Removed duplicate:", removed)

        else:
            j += 1

print("Final list:", numbers)