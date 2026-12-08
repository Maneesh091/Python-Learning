# A function is a reusable block of code designed to perform a particular task.
def function():
    print("maneesh singh")

function()

'when you have toe write the same logic again and again the you can write a function' 
'suppose you have to WAP to print the sq of a number'

# num = 5
# print(num * num)

# num = 8
# print(num * num)

# num = 12
# print(num * num)

def square(num): #def keyword is used to define a function 
    print(num*num)

square(5)
square(8)
square(12)

def greet(name): #parameter
    print(f"hello {name}")
    #print("hello",name)
greet("maneesh") # Arguments

def sum(a,b): 
    print(a+b)
sum(2,3)
# a and b are parameters — variables mentioned in the function definition.
# 10 and 20 are arguments — actual values passed during the function call.
# you can give a default value to a parameter and when there is no argument passed it uses default value

def greet(name="maneesh"):
    print("hello",name)

greet() #default name will be used
greet("naman") #parameterised value is used

# genrally each functionhave some return type either it is none or it will return something else
# you can use return to send back a value by function calling and can store to reuse it 

# function with many parameteres 
def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b

    return addition, subtraction, multiplication

result = calculate(10, 5) #basically this is a tuple and you can unpack it 

print(result)

#unpacking
add,substract,multiplication = result
print(add)
print(substract)
print(multiplication)


