# This is called variable scope — where a variable can be accessed.

# local variable 
# A variable created inside a function is generally accessible only inside that function.
def show():
    message = "Hello Python"
    print(message)

show()

# print(message)  # Error: message is not defined here because here scope is not defined

# Global variable
# A variable created outside a function can generally be accessed inside it.
name = "Maneesh"

def show():
    print(name)

show()

name = "aman"
print(name)

# *args used when we need many arguments and with clean code 
#Suppose you want to create a function that adds numbers 3,5,10. 

def add(a, b,c):
    return a + b + c

print(add(10, 20, 30))

#but what about if you need more parameter adding upto it make incovenient python provides *args for this 
def add(*numbers):
    total = 0

    for num in numbers:
        total += num

    return total

print(add(10, 20))
print(add(10, 20, 30))
print(add(10, 20, 30, 40, 50))

'''What is happening?
- *args accepts a variable number of positional arguments.
- Python collects those arguments into a tuple.
- You can iterate over that tuple using a loop.'''

''' *args → Tuple
- **kwargs → Dictionary'''

'''kwargs — Variable number of keyword arguments
You already learned *args, which collects positional arguments into a tuple.

**kwargs collects keyword arguments into a dictionary.'''

def display(**data):
    for key, value in data.items():
        print(key, ":", value)

display(name="Maneesh", age=21,adress="hamripur" , grade = "S")