# a = int(input("provide a number: "))
# b = int(input("provide the exponent: "))
# power = a
# for i in range(b-1):
#     power = power*a
# print(f"{power}")    
    



# Write a Python program to calculate the power of a number.

# base = 2
# exponent = 3

# result = base ** exponent

# print("Result:", result)





# Calculate power using pow()

# base = int(input("Enter base: "))
# exponent = int(input("Enter exponent: "))

# result = pow(base, exponent)

# print("Power:", result)





# Calculate power using a for loop

# base = 2
# exponent = 5

# result = 1

# for i in range(exponent):
#     result = result * base

# print("Power:", result)





# Calculate power using a function

# def calculate_power(base, exponent):
#     result = 1

#     for i in range(exponent):
#         result *= base

#     return result


# base = int(input("Enter base: "))
# exponent = int(input("Enter exponent: "))

# answer = calculate_power(base, exponent)

# print("Power:", answer)






# Calculate power using recursion

# def calculate_power(base, exponent):

#     if exponent == 0:
#         return 1

#     return base * calculate_power(base, exponent - 1)


# print(calculate_power(2, 5))





# Calculate power using the exponentiation by squaring method

def fast_power(base, exponent):

    if exponent == 0:
        return 1

    if exponent % 2 == 0:
        half = fast_power(base, exponent // 2)
        return half * half

    else:
        return base * fast_power(base, exponent - 1)


print("Result:", fast_power(2, 10))
