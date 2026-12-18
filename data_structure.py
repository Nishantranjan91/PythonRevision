# A List stores multiple items in a single variable. It is ordered, changeable, and allows duplicate values
# Example of List
# fruits = ["Apple", "Banana", "Mango", "Apple"]
# print(fruits)
# print(fruits[0])

# # Add a new item
# fruits.append("Orange")

# print(fruits)




#A Tuple stores multiple items in an ordered collection, but you cannot change its items after creation
# Example of Tuple
colors = ("Red", "Green", "Blue")

# print(colors)
# print(colors[1])
# print(len(colors))




#A Set stores unique items. It automatically removes duplicate values, and its items do not have a fixed order
# Example of Set
# numbers = {10, 20, 30, 20, 40}

# print(numbers)

# # Add a new item
# numbers.add(50)

# print(numbers)




#A Dictionary stores data in key: value pairs. It is useful when you want to access information using a key.
# Example of Dictionary
# student = {
#     "name": "Rahul",
#     "age": 21,
#     "course": "Python"
# }

# print(student)
# print(student["name"])

# # Update a value
# student["age"] = 22

# print(student)





# A String stores a sequence of characters. Strings are ordered and immutable, meaning their characters cannot be changed directly
# Example of String
# name = "Nishant Ranjan"

# print(name)
# print(name[0])
# print(name.upper())
# print(len(name))




# Find the largest element in a list
# numbers = [10, 25, 7, 45, 18, 32]

# largest = numbers[0]

# for num in numbers:
#     if num > largest:
#         largest = num

# print("Largest element:", largest)





# Implement Stack using a Python List
# stack = []

# # Push operation
# stack.append(10)
# stack.append(20)
# stack.append(30)

# print("Stack:", stack)

# # Pop operation
# stack.pop()

# print("After Pop:", stack)

# # Display top element
# print("Top element:", stack[-1])




# Implement a Singly Linked List
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None


# class LinkedList:
#     def __init__(self):
#         self.head = None

#     def insert(self, data):
#         new_node = Node(data)

#         if self.head is None:
#             self.head = new_node
#             return

#         current = self.head

#         while current.next:
#             current = current.next

#         current.next = new_node

#     def display(self):
#         current = self.head

#         while current:
#             print(current.data, end=" -> ")
#             current = current.next

#         print("None")


# ll = LinkedList()

# ll.insert(10)
# ll.insert(20)
# ll.insert(30)
# ll.insert(40)

# ll.display()




# Implement Queue using Python
# from collections import deque

# queue = deque()

# # Enqueue operation
# queue.append(10)
# queue.append(20)
# queue.append(30)
# queue.append(40)

# print("Queue:", list(queue))

# # Dequeue operation
# queue.popleft()

# print("After Dequeue:", list(queue))

# # Front element
# print("Front element:", queue[0])





# Binary Search Tree
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None
#         self.right = None


# class BST:
#     def insert(self, root, data):

#         if root is None:
#             return Node(data)

#         if data < root.data:
#             root.left = self.insert(root.left, data)

#         elif data > root.data:
#             root.right = self.insert(root.right, data)

#         return root

#     def search(self, root, key):

#         if root is None or root.data == key:
#             return root

#         if key < root.data:
#             return self.search(root.left, key)

#         return self.search(root.right, key)


# bst = BST()
# root = None

# values = [50, 30, 70, 20, 40, 60, 80]

# for value in values:
#     root = bst.insert(root, value)

# result = bst.search(root, 60)

# if result:
#     print("Element found:", result.data)
# else:
#     print("Element not found")





# Graph Traversal using BFS

# from collections import deque

# graph = {
#     'A': ['B', 'C'],
#     'B': ['D', 'E'],
#     'C': ['F'],
#     'D': [],
#     'E': ['F'],
#     'F': []
# }


# def bfs(graph, start):

#     visited = set()
#     queue = deque([start])

#     visited.add(start)

#     while queue:

#         node = queue.popleft()

#         print(node, end=" ")

#         for neighbor in graph[node]:

#             if neighbor not in visited:
#                 visited.add(neighbor)
#                 queue.append(neighbor)


# bfs(graph, 'A')






# Store student marks and calculate the total and average
# marks = [75, 80, 65, 90, 85]

# # Print all marks
# print("Student Marks:", marks)

# # Calculate total
# total = sum(marks)

# # Calculate average
# average = total / len(marks)

# print("Total Marks:", total)
# print("Average Marks:", average)






# Store Fixed Values
# employee = ("Nishant", 101, "Data Analyst", 25000)

# print("Name:", employee[0])
# print("ID:", employee[1])
# print("Position:", employee[2])
# print("Salary:", employee[3])





# Store Data in Key-Value Pairs
# student = {
#     "name": "Nishant",
#     "age": 22,
#     "python": 85,
#     "sql": 90,
#     "power_bi": 80
# }

# print("Student Name:", student["name"])
# print("Age:", student["age"])

# total = (
#     student["python"] +
#     student["sql"] +
#     student["power_bi"]
# )

# print("Total Marks:", total)
# print("Average:", total / 3)





# Store Unique Values
# numbers = [10, 20, 10, 30, 40, 20, 50, 30]

# unique_numbers = set(numbers)

# print("Original List:", numbers)
# print("Unique Numbers:", unique_numbers)





# Last In, First Out
stack = []

# PUSH: Add elements
stack.append(10)
stack.append(20)
stack.append(30)

print("Stack:", stack)

# POP: Remove last element
removed = stack.pop()

print("Removed Element:", removed)
print("Updated Stack:", stack)

# PEEK: View top element
print("Top Element:", stack[-1])