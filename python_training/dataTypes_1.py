# Getting the Data Type
# x = 5
# print(type(x))

# Built-in Data Types
# Text Type:	str
# Numeric Types:	int, float, (complex Not Important)
# Sequence Types:	list, tuple, range
# Mapping Type:	dict
# Set Types:	set, (frozenset Not Important)
# Boolean Type:	bool
# Binary Types:	bytes, (bytearray, memoryview Not Important)
# None Type:	NoneType

# Example	Data Type	Try it
# x = "Hello World"	str	
# x = 20	int	
# x = 20.5	float	
# x = ["apple", "banana", "cherry"]	list	
# x = ("apple", "banana", "cherry")	tuple	
# x = range(6)	range	
# x = {"name" : "John", "age" : 36}	dict	
# x = {"apple", "banana", "cherry"}	set	
# x = True	bool	
# x = b"Hello"	bytes	
# x = None	NoneType

# Dict
# student = {
#     "name": "Sahil",
#     "age": 22,
#     "course": "Python"
# }

# print(student)
# print(student["name"])
# print(student["age"])

# set
# fruits = {"apple", "banana", "cherry"}
# print(fruits)
# fruits = {"apple", "banana", "cherry", "apple"}

# print(fruits)
# print(type(fruits))
# fruits.add("mango")       # Adds a new element

# fruits.remove("banana")   # Removes an element

# print(fruits)

# Bytes(mutable)
# x = b"Hello"

# print(x)
# print(type(x))
# print(x[3])

# bytearray(Immutable)
# x = bytearray([65, 66, 67])

# x[0] = 69
# print(x)

# Random Number
# import random

# print(random.randrange(1, 10))

# Python Casting
# Casting means converting one data type into another.
# Function	Meaning	Example	Output
# int()	Converts to integer	int(5.8)	5
# float()	Converts to decimal	float(5)	5.0
# str()	Converts to text	str(50)	"50"

# String

# a='hello'
# print(a[-1:-6:-1])

# l=[1,2,3,54,5,6,7,8,9]

# for i in range(len(l)-1,0,-1):
#     print(l[i])

# String Concatenation
# a = "Hey"
# b = "Sahil"
# c = a + " " + b
# # print(c)

# # F-string
# age = 23
# height = 5.8
# name = f"My name is Sahil and I am {age} years old and I am {height} feet tall"
# # print(name)

# # Modifier
# price = 59
# txt = f"The price is {price:.2f} dollars"
# print(txt)

# txt = "Hello, welcome to my world."

# x = txt.index("e", 5, 10)

# print(x)

# Python Booleans
# x = 5
# y = 10 
# print(x > y)
# print(x < y) 

# Print the result of 10 > 9
# print(10 > 9)

# Print the result of 10 == 9
# print(10 == 9)

# Print the result of bool("Hello")
# print(bool("Hello"))

# Print the result of bool(0)
# print(bool(0))

# x = ["apple", "banana"]
# y = ["apple", "banana"]
# z = x

# print(x is z)
# print(x is y)
# print(x == y) #checks the value

# Create variables
# a = 15 
# b = 4
# Print modulus
# print(a%b)
# Print floor division
# print(a//b)
# Print power
# print(a**b)
# Add 10 to a
# a+=10
# 1. Mutable (Changeable)
# Mutable means you can change the original data after creating it.

# Example: List
# fruits = ["apple", "banana"]fruits[0] = "mango"print(fruits)

# 2. Immutable (Unchangeable)
# Immutable means you cannot change the original data after creating it.

# Example: String
# name = "Hello"

# name[0] = "Y"

# # print(name)
# Data type	Mutable / Immutable
# int	Immutable
# float	Immutable
# str	Immutable
# bool	Immutable
# list	Mutable
# tuple	Immutable
# set	Mutable
# dict	Mutable
# bytes	Immutable
# bytearray	Mutable