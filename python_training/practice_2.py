# x = min(5, 10, 25)
# y = max(5, 10, 25)

# print(x)
# print(y)

# abs cnvert to positive
# x = abs(-7.00025)
# print(x)
# x = pow(2, 3)
# print(x)

# import math

# print(dir(math))


# import math

# x = math.sqrt(64)
# x = math.ceil(x)
# print(x)

# Convert from JSON to Python:

# import json
# x =  '{ "name":"John", "age":36, "city":"New York"}'
# y = json.loads(x)
# print(y)


# Convert from Python to JSON:
# import json
# x = {
#   "name": "John",
#   "age": 30,
#   "city": "New York"
# }
# # convert into JSON:
# y = json.dumps(x)
# print(y)

# Convert Python objects into JSON strings, and print the values:
# import json

# print(json.dumps({"name": "John", "age": 30}))
# print(json.dumps(["apple", "bananas"]))
# print(json.dumps(("apple", "bananas")))
# print(json.dumps("hello"))
# print(json.dumps(42))
# print(json.dumps(31.76))
# print(json.dumps(True))
# print(json.dumps(False))
# print(json.dumps(None))

# Convert a Python object containing all the legal data types:
# import json

# x = {
#   "name": "John",
#   "age": 30,
#   "married": True,
#   "divorced": False,
#   "children": ("Ann","Billy"),
#   "pets": None,
#   "cars": [
#     {"model": "BMW 230", "mpg": 27.5},
#     {"model": "Ford Edge", "mpg": 24.1}
#   ]
# }

# print(json.dumps(x, indent=4, sort_keys=True))
# seperator
# print(json.dumps(x, indent=4, separators=(". ", " = ")))

# INDENT
# use four indents to make it easier to read the result:
# print(json.dumps(x, indent=4))

# RegEx in Python

# import re
# print(dir(re))

# import re

# txt = "The rain in Spain"
# x = re.search("^The.*Spain$", txt)
# if x:
#   print("YES! We have a match!")
# else:
#   print("No match")

# import re

# txt = "The rain in Spain"
# x = re.search("\s", txt)

# print("The first white-space character position is:", x.start())

# split string
# import re
# txt = "The rain in Spain"
# x = re.split("\s", txt, 3)
# print(x)

# TIME DELTA
# from datetime import datetime

# date1 = input("DD-MM-YYYY HH:MM: ")
# date2 = input("DD-MM-YYYY HH:MM: ")

# a = datetime.strptime(date1, "%d-%m-%Y %H:%M")
# b = datetime.strptime(date2, "%d-%m-%Y %H:%M")

# difference = b - a

# print("Difference:", difference)

# class Solution(object):
#     def deleteDuplicates(head):
#         start = head
#         while start and start.next:
            
#             if start.val == start.next.val:
#                 start.next = start.next.next
#             else:
#                 start = start.next
#         return head

# print(10<15)

# try:
#   print(x)
# except NameError:
#   print("Variable x is not defined")
# except:
#   print("Something else went wrong")