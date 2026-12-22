# Read a file -
file = open("filter.py")
print(file.read())




# file = open(r"C:\Users\HP\Downloads\PostgreSQL(class-10).pdf.main.py")
# print(file.read())





#create a function
#open("null.txt",'x')




# #write a file
# file = open("push.txt",'w')
# file.write("hello this is a sample file that I have created")
# #close the file
# file.close()






# #write a file
# file = open("push.txt",'a')
# file.write("hello this is a sample file that I have created")
# #close the file
# file.close()




# with open("prime.py",'r') as fs:
#     print(fs.read())





# Record Management
# Writing student records into a file

# file = open("students.txt", "w")

# file.write("Rahul,85\n")
# file.write("Amit,90\n")
# file.write("Neha,95\n")

# file.close()

# # Reading student records

# file = open("students.txt", "r")

# data = file.read()

# print("Student Records:")
# print(data)

# file.close()





# Add New Employee Records
# Adding new employee records

file = open("employees.txt", "a")

file.write("101, Rahul, Developer\n")
file.write("102, Amit, Tester\n")
file.write("103, Neha, Designer\n")

file.close()

# Displaying all employee records

file = open("employees.txt", "r")

print(file.read())

file.close()