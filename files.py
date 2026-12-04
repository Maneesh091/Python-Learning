# # file = open("filename.txt", "mode")



# name = "maneesh"
# # writing the data in a file by default it is opened it raed mode btw
# file = open("myfile.txt", "w")  # Open a file in write mode
# file.write(name + "\n")  # Write the name to the file
# file.write("Hello, this is a sample text file.\n")  # Write some content

# file.close()  # Close the file

# # reading the data from a file 
# file = open("hello.txt", "r")  # Open the file in read mode
# content1 = file.read()  # Read the content of the file complete file ko read karta h 
# print(content1)  # Print the content of the file
# file.close()  # Close the file means ab is file ko close kar diya h ab is file ko read nahi kar sakte h dobara open karna hoga 

# file = open("info.txt", "r")  # Open the file in read mode
# content1 = file.read()  # Read the whole content of file 
# print(content1)  # Print the content of the file

# content2 = file.readline()  # Read the first line of the file
# print(content2)  # Print the first line of the file

# content3 = file.readlines()  # Read all lines of the file into a list
# print(content3)  # Print the list of lines from the file
# file.close()  # Close the file

# # how to data in a file in append mode
# file = open("info.txt", "a")  # Open the file in append mode
# file.write("\nI am learning Python.")  # Append new content to the file
# file=open("info.txt", "r")  # Open the file in read mode to check the content after appending
# content4 = file.read()  # Read the content of the file after appending
# print(content4)  # Print the content of the file after appending

# # industry based and better approach for not to close with close() file after every 
# # operation is to use with statement which automatically closes the file after the block of code is executed.
# with open("student.txt", "r") as file:
#  data = file.read()
# print(data) # closed after all execution automatically 

# # assignment = "This is an assignment file."
# # with open("assignment.txt", "w") as file:
# # file.write(assignment)  # Write the assignment content to the file 

#     # make a file file in append mode save the 5 student mark and name on that file using function 

# with open("student_marks.txt", "a") as xyz:
#     name = input("Enter student name: ")
#     marks = int(input("Enter student marks: "))
#     xyz.write(name + " - " + marks + "\n")

# print("Student record saved!") 
 # Append student name and marks to the file

#  To delete a file, you must import the OS module, and run its os.remove() function:
from importlib.resources import path
import os # this is a python built-in module that provides functions for interacting with the operating system.
print(os.name) # it will print the name of the operating system
if os.path.exists("demo.txt"): # it will check if the file student_marks.txt exists in the current directory or not
	os.remove("demo.txt") # it will delete the file student_marks.txt from the current directory
	print("File deleted successfully!") # it will print the message if the file is deleted successfully
else:
    print("File does not exist!") # it will print the message if the file does not exist
