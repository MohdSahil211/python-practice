# # *args allows a function to accept any number of positional arguments.
# def add(*args):
#     print(args)

# add(10, 20, 30, 40, 50)

# calculates the product of any number of values:
# def my_function(*numbers):
#   total = 1
#   for num in numbers:
#     total *= num
#   return total

# print(my_function(1, 2, 3))
# print(my_function(10, 20, 30, 40))
# print(my_function(5))

# Finding the maximum value:
# def my_function(*numbers):
#   if len(numbers) == 0:
#     return None
#   max_num = numbers[0]
#   for num in numbers:
#     if num > max_num:
#       max_num = num
#   return max_num

# print(my_function(3, 7, 2, 9, 1))


# def add(*number):
#     c=0
#     for i in number:
#         c=c+i
#     return c

# add(2,3,4,5,6,7)

# t=(1,2,3,4)

# print(t[0])
# print(t[1])

# print(t[0]+t[1])

# def ans():
#     print("hiii")
# ans()
# ans()
# ans()
# ans()

# Fahrenheit to Celsius several times
# def fahrenheit_to_celsius(fahrenheit):
#     return (fahrenheit - 32)*5/9
# print(fahrenheit_to_celsius(96))
# print(fahrenheit_to_celsius(32))
# print(fahrenheit_to_celsius(64))

# kg to pounds
# def kg_to_pounds(kg):
#     return (kg * 2.20462)
# print(kg_to_pounds(2))
# print(kg_to_pounds(22))
# print(kg_to_pounds(222))

# def get_greeting():
#   return "Hello from a function"

# print(get_greeting())

# arguments
# def name(nm):#nm is the parameter
#     print(nm + " anything") #anything will be the surname 
# name("sam") #single argument
# name("ary")

# Mixing Positional and Keyword Arguments
# 1-
# def my_function(animal, gender, name, age):
#   print("I have a", age, "year old", animal, "named", name,"& she is a",gender)
# my_function("dog", "female", name = "Buddy", age = 5)
# 2-
# def all(fruit,drink,vegetable):
#     print(fruit,"is my fav.",drink ," is the best","and i never tasted",vegetable)
# all("apple","coke zero",vegetable = "onion")

# def my_function(x, y):
#   return x + y
# result = my_function(5, 3)
# print(result)

# positional only argument
# def all(age,/):
#     print("she is",age,"year old")
# all(5)

# keyword only arguments
# def all(*,age):
#     print("she is",age,"year old")
# all(age = 5)

# mixing both
# def all(name,age,/,*,gender,scl):
#     print("she is",name,"she is",age,"year old","she is a",gender,"& she studies in",scl)
# all("sia",4,gender= "girl",scl="rps")

# *args accepts only positional arguments
# def my_function(*args):
#   print("Type:", type(args))
#   print("First argument:", args[0])
#   print("Second argument:", args[1])
#   print("All arguments:", args)

# my_function("Emil", "Tobias", "Linus")

# A function that calculates the sum of any number of values:

# def all(*nums):
#     sum = 0
#     for x in nums:
#      sum += x
#     return sum
# print(all(1,2,3))

# find the max value
# def all(*value):
#     # if len(value) == 0:
#     #     return None
#     max_num = 0
#     for x in value:
#         if x > max_num:
#             max_num = x
#     return max_num
# print(all(1,3,6,7,8,9))

# **kwrgs accepts only keyword arguments

# def my_function(username, **details):
#   print("Username:", username)
#   print("Additional details:")
#   for key, value in details.items():
#     print(" ", key + ":", value)

# my_function("emil123", age = 25, city = "Oslo", hobby = "coding"

# Combining *args and **kwargs

# def my_function(title, *args, **kwargs):
#   print("Title:", title)
#   print("Positional arguments:", args)
#   print("Keyword arguments:", kwargs)

# my_function("User Info", "Emil", "Tobias", age = 25, city = "Oslo")

# Decorator
# def my_decorator(func):

#     def wrapper(*args, **kwargs):
#         print("Starting function...")

#         func(*args, **kwargs)

#         print("Function completed!")

#     return wrapper


# @my_decorator
# def greet(name):
#     print("Hello", name)


# greet("Rahul")

# def hello(func):
#     def hi():
#         return func().upper()
#     return hi
# @hello
# def hey():
#     return "Hey Bro"

# @hello
# def otherfunction():
#   return "I am speed!"

# print(hey())
# print(otherfunction())

# multi decorator
# def changecase(func):
#   def myinner():
#     return "yoo" + func().upper()
#   return myinner 

# def addgreeting(func):
#   def myinner():
#     return " Hello " + func() + " Have a good day!"
#   return myinner

# @changecase
# @addgreeting
# def myfunction():
#   return "Tobias"

# print(myfunction())

# Try returning the name from a decorated function and you will not get the same result:
# def myfunction(func):
#   def myinner():
#      return " Hello " + func() + " Have a good day!"
#   return myinner

# @myfunction
# def myfunc():
#   return "Tobias"

# print(myfunc.__name__)


# Import functools.wraps to preserve the original function name and docstring.

# import functools
# def myfunction(func):
#     @functools.wraps(func)
#     def myinner():
#      return " Hello " + func() + " Have a good day!"
#     return myinner

# @myfunction
# def myfunc():
#     return "Tobias"

# print(myfunc.__name__)

# def myfunction():
#   return "Have a great day!"

# print(myfunction.__dir__())

# x=lambda x:x+10
# print(x(10))

# def myfunc(n):
#   return lambda a : a * n

# mx=myfunc(10)
# print(mx(5))

# def myfunc(n):
#   return lambda a : a * n

# x = myfunc(2)
# y = myfunc(3)

# print(x(11))
# print(y(11))

# print multiply numbers
# numbers = [1, 2, 3, 4, 5]
# doubled = list(map(lambda x: x * 2, numbers))
# print(doubled)

# print prime numbers
# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
# print(odd_numbers)

# print sorted
# num = [("Emil", 25), ("Tobias", 22), ("Linus", 28)]
# sort_std = list(sorted(num, key = lambda x:x[0]))
# print(sort_std)


# Recursion
# def factorial(n):
#     if n == 0 or n == 1:
#      return 1
#     else:
#      return n*(n-1)

# print(factorial(6))
\
# fibonacci sum
# def fibonacci(n):
#     if n <=1:
#      return n
#     else:
#         return fibonacci(n-1) + fibonacci(n-2)
# print(fibonacci(10))

# list sum

# def all(n):
#     if len(n) == 0:
#         return 0
#     else:
#         return n[0] + all(n[1:])

# d_list = [1,4,6,8,5,9]
# print(all(d_list))

# Find mx value from list
# def all(n):
#     if len(n) == 0:
#         return 0
#     else:
#         max_val = all(n[1:])
#         return n[0] if n[0] > max_val else max_val

# d_list = [1]
# print(all(d_list))

# Recursion depth limit
# import sys
# print(sys.getrecursionlimit())

# def all(n):
#     count = 1
#     while count <= n:
#         yield count
#         count += 1
# for num in all(5):
#     print (num)

# def all(n):
#     for i in range(n):
#         yield i
# gen = all(1000)
# print(next(gen))
# print(next(gen))

# def fibonacci():
#     a,b=0,1
#     while True:
#      yield a
#      a, b=b, a+b
# gen = fibonacci()
# for x in range(10):
#  print(next(gen))



# class Solution(object):
#     def removeDuplicates(self, nums):
#         print(type(nums))
#         result=list(set(nums))
#         return result


# s=Solution()
# l=[0,0,1,1,1,2,2,3,3,4]
# print(s.removeDuplicates(l))

# class Solution(object):
#     def mergeTwoLists(self, list1, list2):
#         result = []

#         for i in list1:
#             result.append(i)

#         for i in list2:
#             result.append(i)

#         result.sort()

#         return result

# s=Solution()

# l=[1,2,4]
# l2=[1,3,4]
# print(s.mergeTwoLists(l,l2))


# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


# class Solution(object):
#     def mergeTwoLists(self, list1, list2):
#         result = []

#         while list1:
#             result.append(list1.val)
#             list1 = list1.next

#         while list2:
#             result.append(list2.val)
#             list2 = list2.next

#         result.sort()

#         dummy = ListNode()
#         current = dummy

#         for i in result:
#             current.next = ListNode(i)
#             current = current.next

#         return dummy.next



# # Creating first linked list: 1 -> 2 -> 4
# l1 = ListNode(1, ListNode(2, ListNode(4)))

# # Creating second linked list: 1 -> 3 -> 4
# l2 = ListNode(1, ListNode(3, ListNode(4)))

# s = Solution()
# ans = s.mergeTwoLists(l1, l2)

# # Printing the result
# while ans:
#     print(ans.val, end=" ")
#     ans = ans.next


# class Solution(object):
#     def removeElement(self, nums, val):
#         """
#         :type nums: List[int]
#         :type val: int
#         :rtype: int
#         """
#         k = 0
#         for i in len(nums):
#             if nums[i] != val:
#                 k += 1
#             else:
#                 continue
#         return k

# class Solution(object):
#     def removeElement(self, nums, val):
#         k = 0

#         for i in range(len(nums)):
#             if nums[i] != val:
#                 nums[k] = nums[i]
#                 k += 1

#         return k
    

#question 69 sqrt
# class Solution(object):
#     def mySqrt(self, x):
#         """
#         :type x: int
#         :rtype: int
#         """
#         if x == 0:
#          return 0

#         for i in range(x + 1):
#          if i * i <= x:
#             continue
#          else:
#             return i - 1
#         return x




def plusOne(digits):
    for i in range(len(digits) - 1, -1, -1):
        print(i)

        if digits[i] < 9:
            digits[i] += 1
            return digits

        digits[i] = 0

    return [1] + digits


print(plusOne([1,2,3,4,8,9]))