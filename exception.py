# a = int(input("provide your numbers:-"))
# b = int(input("provide your numner:"))

# try:
#     print(a/b)
# except Exception as err:
#     print(f"sorry an error occured as {err}") 
# print(a+b)       




# a = int(input("provide your numbers:-"))
# b = int(input("provide your numner:"))

# try:
#     print(a/b)
# except ZeroDivisionError as err:
#     print(f"sorry an error occured as {err}") 
# print(a+b)   




a = int(input("provide your numbers:-"))
b = int(input("provide your numner:-"))
c = int(input("provide your numbers:-"))

# try:
#     print(a/b)
# except Exception as err:
#     print(f"sorry an error occured as {err}") 
# print(a+b-c)       




#  a = int(input("provide your numbers:-"))
# # b = int(input("provide your numner:"))

# try:
#     print(a/b)
# except ZeroDivisionError as err:
#     print(f"sorry an error occured as {err}") 
# else:
#     print("There was no errors")    
# print(a+b)  





#  a = int(input("provide your numbers:-"))
#  b = int(input("provide your numner:"))

# try:
#     print(a/b)
# except ZeroDivisionError as err:
#     print(f"sorry an error occured as {err}") 
# else:
#     print("There was no errors")  
# finally:
#     print("I will execute no matter what !!")
# print(a+b)





# try:
#     age = int(input("Enter age:"))
#     if age < 18:
#         raise Exception("You must be 18+")
#     print("access granted")
# except Exception as e:
#     print("Error:", e)




# ivision by Zero
# try:
#     a = 10
#     b = 0
#     result = a / b
#     print("Result:", result)

# except ZeroDivisionError:
#     print("Error: Cannot divide by zero!")




# Invalid Input
try:
    num = int(input("Enter a number: "))
    print("Your number is:", num)

except ValueError:
    print("Error: Please enter a valid number!")