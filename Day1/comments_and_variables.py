print("Welcome Durgesh Yaduvanshi")
# print(20+30)

# Single line comment
# Python is an easy programming lanaguage


# Multi-line comments in python
# eg 1

# python is easy to learn
# python is easy to debug


# or eg 2

# you can also put multline comment in python with manually

"""
Easy to learn and read because of simple syntax.
Free and open source.
Cross-platform—works on Windows, macOS, and Linux.
Large standard library and many third-party packages.
Useful for many areas, including:
Web development
Automation and testing
Data science
Artificial intelligence
Machine learning
Desktop applications
"""

# or
"""
Easy to learn and read because of simple syntax.
Free and open source.
Cross-platform—works on Windows, macOS, and Linux.
Large standard library and many third-party packages.
Useful for many areas, including:
Web development
Automation and testing
Data science
Artificial intelligence
Machine learning
Desktop applications
"""


# Variable
a = 10
b = 20
s = "Welcome"
Grade = "A"
print(type(a))
print(type(s))
print(type(Grade))
print(a)
print(b)

a = 10
b = 30
print(a, b)
print(a + b)


#Example 3 

a,b,c=10,20,"Welcome"
print(a,b,c)


#Example 4
a=100
b=100
c=100
a,b,c=100,100,100
#OR
a=b=c=100
print(a,b,c)


#Example 4: Swapping of two variables
a=10
b=20
print(a,b) #belore swapping a =10 and b=20

#After swapping variable value will be 
b,a=a,b 
print(a,b)
#After swapping a=20 and b=10


#Example 5 : Python is dyamically type programming because we can change the value of variable into any data type or any value with same variable 
a=10
print(a) # here value of variable will be print a=10

a=20
print(a) # Here value of variable will be print a=20

a= "Welcome message"
print(a) # here value of variable will be print Welcome Message 



#A variable is a name used to store a value.

name = "Durgesh"
age = 25
height = 5.8
is_student = True

# Python automatically determines the data type:
print(name)       # Durgesh
print(type(age))  # <class 'int'>


#Rules for naming variables
# Must start with a letter or underscore.
# Can contain letters, numbers, and underscores.
# Cannot start with a number.
# Cannot use Python keywords.
# Names are case-sensitive.

first_name = "Durgesh"  # valid
_age = 25               # valid
# 1name = "Test"        # invalid

#Multiple assignment
x, y, z = 10, 20, 30

#Changing a variable
value = 10
value = 20
print(value)  # 20

#Python variables can also change their data type:
data = 10
data = "Hello"


#A variable is a name that refers to an object stored in memory:

age = 25 
#Here, age refers to the integer object 25.

#2. Python is dynamically typed
#You do not declare the type explicitly
value = 10
value = "Python"
# The same variable can refer to objects of different types.


#3. Variables can reference the same object
a = 10
b = a

print(a)  # 10
print(b)  # 10
#Both a and b refer to the value 10.

#4. Mutable and immutable objects
#Immutable objects cannot be changed directly:

x = 10
x = x + 1
#A new integer object is created.

#Mutable objects can be changed:
numbers = [1, 2, 3]
numbers.append(4)

print(numbers)  # [1, 2, 3, 4]
#Lists, dictionaries, and sets are mutable.

#5. Variable scope
#Scope determines where a variable can be accessed:
x = 10  # global variable

def show_value():
    y = 20  # local variable
    print(x)
    print(y)

show_value()
#x is global, while y exists only inside the function.

#6. Check a variable’s type
name = "Durgesh"

print(type(name))  # <class 'str'>
#In summary, Python variables are names pointing to objects, and their type is determined automatically at runtime.