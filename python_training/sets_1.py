# l=[2,4,3,4,2,3,4,5,6,6,1,10,10]
# print(set(l))

# l = {2,4,6,4}

# # print(set(l))

# print(l)
# print(id(l))

# k={2,4,6,4}
# print(id(k))

# a = {10, 20, 30, 40, 50}
# b = {"apple", "banana", "mango", "grapes"}

# print("Numbers:", a)
# print("Strings:", b)

# a = {2, 5, 7, 1, 4, 6, 3}
# b = {"apple", "banana", "mango", "grapes"}

# print(a)
# print(b)

# Update
# a = {2, 5, 7, 1, 4, 6, 3}
# b = [10, 20, 30, 40, 50]

# a.union((b))
# print(a)

# Union
# a = {2, 5, 7, 1, 4, 6, 3}
# b = {10, 20, 30, 40, 50}
# c = a.union(b)
# print(c)
# a = {2, 5, 7, 1, 4, 6, 3}
# b = {10, 20, 30, 40, 50}
# c = a|b  #"|" used insted of the union()
# print(c)

# join multiple sets
# a = {"a", "b", "c"}
# b = {1, 2, 3}
# c = {"John", "Elena"}
# d = {"apple", "bananas", "cherry"}

# myset = a|b|c|d
# print(myset)

# intersection 
# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}

# set3 = set1 & set2
# print(set3)


# difference
# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}

# set3 = set2.difference(set1)

# print(set3)

# Python frozenset
# a = frozenset({"apple", "banana", "cherry"})
# print(a)

# size of set in python

# import sys #Python's built-in sys module
# a = {"A", 1, "B", 2, "C", 3}
# print(sys.getsizeof(a))
# 2nd way
# import sys #Python's built-in sys module
# a = {"A", 1, "B", 2, "C", 3}
# print(a.__sizeof__())

# # iterate over a set
# a = set("geEks")

# for i in a.__iter__():
#     print(i)

# Convert the list into an iterator
# a = [10, 20, 30, 40]
# iterator = iter(a)

# Access elements using next()
# print(next(iterator))  
# print(next(iterator))
# print(next(iterator))  
# print(next(iterator))

# # sorting based on key
# a = ["apple", "banaana", "cherry", "date"]
# res = sorted(a, key=len)
# print(res)

# sorted in reverse order
# a = [10, 20, 30, 40, 50, 70, 90, 60, 80]
# res = sorted(a, reverse=True)
# print(res)

# sorted for min and max value
# a = [10, 20, 30, 40, 50, 70, 90, 60, 80]
# sorted_a = sorted(a)
# print(sorted_a[0])
# print(sorted_a[-1])

# Iterate through the set to find min and max value
# s = {-10, -5, -20, -2, -15}
# min_val = float('inf')
# max_val = float('-inf')

# for ele in s:
#     if ele < min_val:
#         min_val = ele
#     if ele > max_val:
#         max_val = ele

# print("min_val)
# print("max_val)

