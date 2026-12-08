# writing our first code 
print("hello maneesh")

# what is pip , it is package manager for paython to manage different modules and package 

maths = 85
science = 90
english = 80

total = maths + science + english

print(total) 

# Python data types
# You must understand these four data types first.
# Data type	Meaning	Example
# int	Whole number	25
# float	Decimal number	85.5
# str	Text	"Maneesh"
# bool	True/False	True 

# type() tells you the data type of a variable.
name = "Maneesh"
age = 22
percentage = 85.5
is_student = True

print(type(name))
print(type(age))
print(type(percentage))
print(type(is_student)) 

# Taking input
# Suppose you want to create a program that asks a student for their name and marks.

name = input("Enter your name: ")
# to take input from user and convert it to integer
marks = int(input("Enter your marks: ")) 
print("Student:", name)
print("Marks:", marks)
print(type(name))
print(type(marks)) 

# you cn use af string to take value of a assigned variable
name= "maneesh singh"
print(f"name is {name}")
