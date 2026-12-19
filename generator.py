# def my_generator():
#     for i in range(5):
#         return i
# print(my_generator())    




# def my_generator():
#     for i in range(5):
#         print(i)
# my_generator()




# def my_generator():
#     for i in range(5):
#         yield i
# gen = my_generator()
# print(next(gen))      




# def my_generator():
#     for i in range(5):
#         yield i
# gen = my_generator()
# print(next(gen))      
# print(next(gen))
# print(list(gen)) 





#generator comprehension
# sequence = (x**2 for x in range(5))
# print(next(sequence))
# print(next(sequence))




#Generator to print numbers from 1 to 5
# def my_generator():
#     for i in range(1, 6):
#         yield i


# # Calling generator
# result = my_generator()

# for num in result:
#     print(num)




# Generator to generate even numbers
# def even_numbers(limit):
#     for i in range(2, limit + 1, 2):
#         yield i


# # Calling generator
# result = even_numbers(10)

# for num in result:
#     print(num)




# Generate even numbers

# def even_numbers():
#     for num in range(1, 21):
#         if num % 2 == 0:
#             yield num


# result = even_numbers()

# for number in result:
#     print(number)




# Generate squares of numbers

# def square_generator(n):
#     for num in range(1, n + 1):
#         yield num ** 2


# squares = square_generator(10)

# for value in squares:
#     print(value)




# Fibonacci series using a generator

# def fibonacci(n):
#     a, b = 0, 1

#     for i in range(n):
#         yield a
#         a, b = b, a + b


# result = fibonacci(10)

# for num in result:
#     print(num)





# Generator pipeline

numbers = [2, 5, 8, 10, 12, 15, 20, 25]


def get_even(nums):
    for num in nums:
        if num % 2 == 0:
            yield num


def get_squares(nums):
    for num in nums:
        yield num ** 2


def greater_than_50(nums):
    for num in nums:
        if num > 50:
            yield num


# Generator pipeline

step1 = get_even(numbers)
step2 = get_squares(step1)
step3 = greater_than_50(step2)

for result in step3:
    print(result)



