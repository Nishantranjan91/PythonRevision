# n = int(input("please provide a number: "))
# for i in range(1,n+1,1):
#     if n%i == 0:
#         print(i) 






# Find all factors of 12.
num = 12

# for i in range(1, num + 1):
#     if num % i == 0:
#         print(i)

    

    


# Count how many factors 20 has.
# num = 20
# count = 0

# for i in range(1, num + 1):
#     if num % i == 0:
#         count += 1

# print("Total factors:", count)






# Find the sum of factors of 10.
# num = 10
# total = 0

# for i in range(1, num + 1):
#     if num % i == 0:
#         total += i

# print("Sum of factors:", total)





# A prime number has exactly two factors: 1 and itself.
num = 7
count = 0

for i in range(1, num + 1):
    if num % i == 0:
        count += 1

if count == 2:
    print("Prime Number")
else:
    print("Not a Prime Number")