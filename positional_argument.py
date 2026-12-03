# def addition(a,b,c):
#     print(a+b+c)

# addition(12,b=13,c=14)






# def multiplication(a,b,c):
#     print(a*b*c)

# multiplication(12,b=10,c=4)





# Adding two numbers
# def add(a, b):
#     print(a + b)

# add(10, 20)





# Displaying student details
# def student(name, age):
#     print("Name:", name)
#     print("Age:", age)

# student("Rahul", 21)




# Addition of Two Numbers
# def add(a, b):
#     result = a + b
#     print("Addition:", result)

# add(10, 20)




# Student Information
# def student(name, age, city):
#     print("Name:", name)
#     print("Age:", age)
#     print("City:", city)

# student("Nishant", 22, "Bihar")





# Calculate Total Marks and Percentage
# def calculate_result(name, maths, science, english):
#     total = maths + science + english
#     percentage = total / 3

#     print("Student Name:", name)
#     print("Total Marks:", total)
#     print("Percentage:", percentage)

# calculate_result("Rahul", 80, 90, 85)






# Calculate Employee Salary
# def salary(name, basic_salary, bonus, deduction):
#     final_salary = basic_salary + bonus - deduction

#     print("Employee:", name)
#     print("Basic Salary:", basic_salary)
#     print("Bonus:", bonus)
#     print("Deduction:", deduction)
#     print("Final Salary:", final_salary)

# salary("Amit", 30000, 5000, 2000)





# Calculate Shopping Bill
# def shopping_bill(customer, product, price, quantity, discount):
#     total = price * quantity
#     discount_amount = total * discount / 100
#     final_amount = total - discount_amount

#     print("Customer:", customer)
#     print("Product:", product)
#     print("Price:", price)
#     print("Quantity:", quantity)
#     print("Total Amount:", total)
#     print("Discount:", discount_amount)
#     print("Final Bill:", final_amount)


# shopping_bill("Nishant", "Laptop", 50000, 2, 10)






# Calculate Student Grade
def student_result(name, maths, science, english, computer, practical):
    total = maths + science + english + computer + practical
    percentage = total / 5

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    else:
        grade = "Fail"

    print("Student:", name)
    print("Total Marks:", total)
    print("Percentage:", percentage)
    print("Grade:", grade)


student_result("Nishant", 90, 85, 80, 95, 90)