# type() function is used to find a type of variable in python. it returns the type of variable in python.
a = 23 # type(a) it will return <class 'int'> because a is an integer
b ='45' # type(a) it will return <class 'str'> because a is a string 

#type casting: type casting is used to convert one data type into another data type in python.
c = int(b) # type(c) it will return <class 'int'> because c is an integer
print(b) # it will print 34 because b is a string
print(c) # it will print 34 because c is an integer

d = float(a) # type(d) it will return <class 'float'> because d is a float
print(d) # it will print 23.0 because d is a float 

# input() function: input() function is used to take input from the user in python. it takes input as a string and returns it.
e = input("Enter a number: ") # it will take input as a string (remember) from user and store it in a variable
print(e) # it will print the input provided by the user
type_e = type(e) # it will return <class 'str'> because e is a string
print(type_e) # it will print <class 'str'> because e is a string