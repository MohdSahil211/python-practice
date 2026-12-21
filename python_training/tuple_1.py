# tuple
# constructor

# a = "Hello"
# b = tuple(a)
# print(b)

# # if statement
# a = ("apple", "mango", "banana", "orange")
# if "Apple" in a:
#     print('Apple is present')
# else:
#     print('Apple is not present')

# # change value tuple
# a = ("apple", "mango", "banana", "orange")
# b = list(a)
# b.append("kiwi")
# a = tuple(b)
# print(a)

# unpacking tuples
# a = ("apple", "mango", "banana", "orange")
# (red,*yellow,pink) = a
# print(yellow)

# Print all items, using a while loop to go through all the index numbers:

# a = ("apple", "banana", "cherry")
# i = 0
# while i < len(a):
#  print(a[i])
#  i = i+1

# multiply tuples
# a = ("apple", "banana", "cherry")
# b = a*2
# print(b)

# length of tuple
# a = ("apple", "banana", "cherry")
# print(len(a))

#Given a tuple of numeric elements and an integer K, 
#the task is to find the K smallest and K largest elements from the tuple.

# t = (2, 4, 3, 6, 8, 11, 1, 9)
# a = sorted(t)
# print(a)
# print(a[0:2])
# print(a[-2:])

# Given a list of numbers, 
# the task is to create a list of tuples where each tuple contains a number and its cube. 
# approach one
# t = [1, 2, 3, 4, 5]
# res = []
# for n in t:
#     res.append((n,n*n*n))
# print(res)

# Adding Tuple to List and Vice - Versa
# a = [1, 2, 3]
# b = (4, 5)
# c = [6, 7]

# Adding b to a can produce [1, 2, 3, (4, 5)] or [1, 2, 3, 4, 5].
# Adding c to b can produce (4, 5, 6, 7).

# a = [1, 2, 3]
# b = (4, 5)
# c = [6, 7]
# d = list(b)
# e = tuple(c)
# print(a+d)
# print(b+e)

# tuple sum
# t = (7, 8, 9, 1, 10, 7)
# sum1 = 0
# for n in t:
#     # sum1 = sum1 + n
#     sum1 += n
# print(sum1)

# # Update Each Element in Tuple List - Python
# a = [(1, 3, 4), (2, 4, 6), (3, 8, 1)] # list of tuples
# x = 4 # element to be added
# res = []
# for n in y:
#   res.append((n+x))
# print(res)

# test_tup1 = (10, 4, 5, 6)
# test_tup2 = (5, 6, 7, 5)
# l=[]
# result=0
# for y in range(len(test_tup1)):
#     a=test_tup1[y]
#     b=test_tup2[y]
#     result=a%b
#     l.append(result)

# print(l)






    

#     res.append (n*n)
# print(res)




# test_tup1 = (10, 4, 5, 6)
# test_tup2 = (5, 6, 7, 5)

# # Printing original tuples
# print("The original tuple 1 : " + str(test_tup1))
# print("The original tuple 2 : " + str(test_tup2))

# # Tuple modulo
# # using zip() + generator expression
# res = tuple(ele1 % ele2 for ele1, ele2 in zip(test_tup1, test_tup2))

# # Printing result
# print("The modulus tuple : " + str(res))

# multiply adjacent elements
t = (1, 5, 7, 8, 10)
res = []
for i in range(len(t) - 1):
    res.append(t[i]*t[i+1])
res = tuple(res)    
print("" + str(res))

