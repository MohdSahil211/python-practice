# thislist = ["apple", "banana", "cherry"]
# for i in range(len(thislist)):
#   print(thislist[i])

# Print all items, using a while loop to go through all the index numbers:
# thistuple = ("apple", "banana", "cherry")
# i = 0
# while i < len(thistuple):
#  print(thistuple[i])
#  i = i+1

# if statement
# a = 33
# b = 200
# if b > a:
#   print("b > a")

# multiple statement
#   age = 20
# if age >= 18:
#   print("You are an adult")
#   print("You can vote")
#   print("You have full legal rights")

# # boolean value
# is_logged_in = True
# if is_logged_in:
#   print("Welcome back!")

# elif
# marks = 99

# if marks >= 90:
#     print("Grade A")

# elif marks >= 70:
#     print("Grade B")

# elif marks >= 50:
#     print("Grade C")

# else:
#     print("Fail")

# age check
# age = 15

# if age < 13:
#   print("You are a child")
# elif age < 20:
#   print("You are a teenager")
# elif age < 65:
#   print("You are an adult")
# elif age >= 65:
#   print("You are a senior")

# else
# a = 200
# b = 33
# if b > a:
#   print("b is greater than a")
# else:
#   print("b is not greater than a")

# if elif else together
# temperature = 2

# if temperature > 30:
#   print("It's hot outside!")
# elif temperature > 20:
#   print("It's warm outside")
# elif temperature > 10:
#   print("It's cool outside")
# else:
#   print("It's cold outside!")

# Validating user input:
# username = "Emil"
# if len(username) > 0:
#     print(f"Welcome,{username}")
# else :
#     print("Fill the username")

# shorthand
# a = 10
# b = 2
# if a > b: print("A is greater then B")

# Syntax
#                 {variable = value_if_true if condition else value_if_false}

# One line, three outcomes:
# a = 300
# b = 310
# shorthand
# print("A") if a > b else print("Q") if a == b else print("x")

# logical operator
# username = input("Enter username: ")
# password = input("Enter password: ")

# is_verified = True

# if username and password and is_verified:
#     print("Login successful")
# else:
#     print("Login failed")


# Nested If 
# x = 41
# if x > 10:
#     print(">10")
#     if x > 20:
#         print(">20")
#     else:
#         print("!>20")


# Match Statement

# day = int(input("Enter the number from 1 - 7 :"))
# match day:
#   case 1:
#     print("Monday")
#   case 2:
#     print("Tuesday")
#   case 3:
#     print("Wednesday")
#   case 4:
#     print("Thursday")
#   case 5:
#     print("Friday")
#   case 6:
#     print("Saturday")
#   case 7:
#     print("Sunday")
#   case _:
#     print("enter a valid number from 1 - 7")

# match days

# day = int(input("Enter the number from 1 - 7 :"))
# match day:
#   case 1 | 2 | 3 | 4 | 5 if day == 4:
#     print("Today is a weekday")
#   case 6 | 7:
#     print("I love weekends!")

# i = int(input("Enter the number: "))


# while loop
# while i < 6:
#     print(i)

#     if i == 3:
#         break

#     i += 1

# Continue statement
# i = int(input("Write number :"))
# while i < 6:
#     i += 1
    
    
#     if i == 3:
#         continue
#     print (i)

# else:
#     print("Anything")

