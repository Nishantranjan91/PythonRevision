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

# file = open("employees.txt", "a")

# file.write("101, Rahul, Developer\n")
# file.write("102, Amit, Tester\n")
# file.write("103, Neha, Designer\n")

# file.close()

# # Displaying all employee records

# file = open("employees.txt", "r")

# print(file.read())

# file.close()





# Count Words, Lines and Characters in a File
# Creating a sample file

# with open("data.txt", "w") as file:
#     file.write("Python is easy to learn.\n")
#     file.write("File handling is interesting.\n")
#     file.write("Python is powerful.")

# Reading the file

# with open("data.txt", "r") as file:
#     content = file.read()

# # Counting words, lines and characters

# words = content.split()
# lines = content.splitlines()
# characters = len(content)

# print("Total Words:", len(words))
# print("Total Lines:", len(lines))
# print("Total Characters:", characters)




# Search for a Particular Word in a File
# Creating a file

with open("notes.txt", "w") as file:
    file.write("Python is a programming language.\n")
    file.write("Java is also a programming language.\n")
    file.write("Python is used in data science.\n")
    file.write("HTML is used to create web pages.\n")

# Taking search input

search_word = input("Enter a word to search: ")

# Searching inside the file

with open("notes.txt", "r") as file:

    lines = file.readlines()

    found = False

    for line_number, line in enumerate(lines, start=1):

        if search_word.lower() in line.lower():

            print("Found in line:", line_number)
            print(line.strip())

            found = True

    if not found:
        print("Word not found!")