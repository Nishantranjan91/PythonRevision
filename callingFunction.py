# def Multiplication(a,b):
#     print(a*b)
# Multiplication(20,2)    



# def Pallindrome(x):
#     rev = 0
#     copy = x
#     while x>0:
#         rev = (rev*10)+(x%10)
#         x = x//10

#     if rev == copy:
#         return True
#     else:
#         return False
# print(Pallindrome(121))  
# print(Pallindrome(45654))
# print(Pallindrome(78987))    
# print(Pallindrome(125478))      





# def addition(a,b):
#     print(a+b)
# addition(b=15,a=20)    # if one variable is mentioned then other variable will must be mention




# Function without parameters
# Function definition
# def greet():
#     print("Hello, Nishant!")

# # Function calling
# greet()





# Function with parameters
# Function definition
# def add(a, b):
#     result = a + b
#     print("Addition:", result)

# # Function calling
# add(10, 20)




# Calling a function without parameters
# def greet():
#     print("Hello, Welcome to Python!")

# # Calling the function
# greet()




# Calling a function with parameters
# def add(a, b):
#     result = a + b
#     print("Sum =", result)

# # Calling the function
# add(10, 20)






# Student Marks Calculator

def student_result(name, maths, science, english):

    total = maths + science + english
    average = total / 3

    print("\nStudent Name:", name)
    print("Total Marks:", total)
    print("Average Marks:", average)

    if average >= 40:
        print("Result: Pass")
    else:
        print("Result: Fail")


# Calling the function
student_result("Rahul", 85, 75, 90)
student_result("Amit", 30, 35, 25)




# Banking System Using Multiple Function Calls

balance = 10000


def check_balance():
    print("Current Balance: ₹", balance)


def deposit(amount):
    global balance

    if amount > 0:
        balance += amount
        print("₹", amount, "Deposited Successfully!")
    else:
        print("Invalid Deposit Amount!")


def withdraw(amount):
    global balance

    if amount <= 0:
        print("Invalid Withdrawal Amount!")

    elif amount > balance:
        print("Insufficient Balance!")

    else:
        balance -= amount
        print("₹", amount, "Withdrawn Successfully!")


def banking_system():
    print("Welcome to Python Banking System")

    check_balance()

    deposit(5000)

    withdraw(3000)

    withdraw(20000)

    check_balance()


# Main Function Call
banking_system()
