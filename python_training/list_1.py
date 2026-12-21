# thislist = ["apple", "banana", "cherry"]
# print(thislist)



# List
# thislist = ["apple", "banana", "cherry"]

# if "apple" in thislist:
#     print("Yes, 'apple' is in the fruits list")
# else:
#     print("No")
# -------------------------------------------------------------
# 1.
# s="a2b3c"
# #aabbbc
# solution


# l=[1,2,[3,4],[[5,6]]]
# [1,2,3,4,5,6]


# 3.sort the elements of list without using an in built function.
# l=[6,4,8,3,0,2,6,8,5,9]


# -----------------------------------------------------------
# Change Item Value
# thislist = ["apple", "banana", "cherry"]
# thislist[2] = "orange"
# print(thislist)

# Python - Add List Items
# Append Items
# thislist = ["apple", "banana", "cherry"]
# thislist.append("orange")
# print(thislist)

# Python - Loop Lists
# thislist = ["apple", "banana", "cherry"]
# for x in thislist:        
#     print(x)

# List Comprehension
# newlist = [expression for item in iterable if condition == True]

# Sort Lists
# thislist = ["orange", "apple", "banana"]
# thislist.sort()
# print(thislist)

# Sort Descending
# thislist = ["orange", "apple", "banana"]
# thislist.sort(reverse=True)
# print(thislist)

# # customize your own sort function
# def myfunc(n):
#   return abs(n - 50)

# thislist = [100, 50, 65, 82, 23]
# thislist.sort(key = myfunc)
# print(thislist)


# thislist = ["apple", "banana", "cherry"]
# [i for i in thislist]


# list1 = ["a", "b" , "c"]
# list2 = [1, 2, 3]

# list1.append(list2)

# print(list1)



# a = 8
# b = 9
# print(max(a,b))

# a = [10,20,30,40,50,60]
# b = [item for item in a if item > 30]
# print(b)

# a = [11, 154, 20, 25]

# Adding 5 to odd numbers
# for i, x in enumerate(a):
#     if x % 2 != 0:
#         a[i] -= 5
# print(a)
# a = [10, 20, 30, 40, 50]
# a = [99 if x == 30 else x for x in a]
# print(a)


# a = [10, 20, 30, 40, 50]

# for i in range(len(a)):
#     if a[i] == 40:
#         a[i] = 99

# print(a)

# list = ["apple", "mango", "banana", "grapes", "orange"]
# print(list)

# s = "a2b3c"
# result = ""

# for i in range(0, len(s), 2):
#     print(i,'iiiiiiiiiiiiiiiiiii')
#     if i+1 < len(s) and s[i+1].isdigit():
#         print('iffff')
#         result += s[i] * int(s[i+1])
#     else:
#         print('else')
#         result += s[i]
#     print(result,i)
#     print('-------------------')

# print(result)

# s = "a2b3c"
# result = []

# for i in range(0, len(s), 2):
#     print(i, 'iiiiiiiiiiiiiiiiiii')
#     if i+1 < len(s) and s[i+1].isdigit():
#         print('iffff')
#         result.append(s[i] * int(s[i+1]))
#     else:
#         print('else')
#         result.append(s[i])
#     print(result, i)
#     print('-------------------')

# print("".join(result))




# l1=[1,2,3,[4,5],[[[6,7]]]]

# # l2=[1,2,3,[4,5,[[6,7]]]]
# l2=[]
# for i in l1:
#     print(i,'iiiii')
#     if type(i) == list:
#         print('iffff')
#         for j in i:
#             print(j,'jjjjj')
#             if type(j) == list:
#                 print('iffff')
#                 for k in j:
#                     if type(k) == list:
#                         print('iffff')
#                     else:
#                         l2.append(k)
#             else:
#                 l2.append(j)
          
#     else:
#         print('elseeeeeeeee')
#         l2.append(i)

#recurrsion method used

# l2=[1,2,3,[4,5,[[6,7]]]]

# l1=[]
# def rec(l):
    
#     for i in l:
#         if type(i) == list:
#             rec(i)
#         else:
#             l1.append(i)
#     return l1

# print(rec(l2))

#recurrsion method 2 used
# list(123)
# def fact(n):
#     if n == 0 or n ==1:
#         return 1
#     else:
#         output=n*fact(n-1)  
#     return output

# print(fact(5))


# print(l2)


# a = [10, 20, 30, 40, 50]
# a[0], a[3] = a[3], a[0]
# print(a)

# a = [10, 20, 30, 40, 50]
# if 80 in a:
#     print("Yes, It's in the list")
# else:
#     print("No, It's not in the list") 

# a = [10, 20, 30, 40, 50]
# a.reverse()
# print(a)

# a = [10, 20, 30, 40, 50]
# rev = a[::-1]
# print(rev)

# a = [10, 20, 30, 40, 50]
# rev = []
# for i in range(len(a)-1, -1, -1):
#     rev.append(a[i])
# print(rev)


# a = [1, 3, 2, 6, 3, 2, 8, 2, 9, 2, 7, 3]
# print(a.count(2))
# print(a.count(3))


# n=int(input("Enter a number: "))
# a = [1, 3, 2, 6, 3, 2, 8, 2, 9, 2, 7, 3]
# count = 0
# for i in a:
#     if i == n:
#         count += 1
# print(count)


# a = [10, 20, 30, 40, 50]
# sum1 = sum(a)
# avg = sum1 / len(a)
# print(avg)
# print(sum1)

# a = [10, 20, 30, 40, 50]
# sum1 = 0
# l = 0

# for val in a:
#     sum1 += val
#     l += 1

# avg = sum1 / l if a else 0
# print(sum1)
# print(avg)  

# a = [123, 456, 789]  
# res = [sum(int(digit) for digit in str(num)) for num in a]
# print(res)  # Output: [6, 15, 24]


# a = [123, 456, 789]
# res = []
# for x in a:
#     sum1 = 0
#     for d in str(x):
#         sum1 +=(int(d))
#     res.append(sum1)
# print(res)  


# a = [123, 456, 789]
# res = []

# for x in a:
#     mult1 = 1
#     for d in str(x):
#         mult1 *= (int(d))
#     res.append(mult1)
# print(res)

# 3.sort the elements of list without using an in built function.
# i used swapping here
# l=[6,4,8,3,0,2,6,8,5,9]
# for i in range(len(l)):
#     for j in range(i+1, len(l)):
#         if l[i] > l[j]:
#             l[i], l[j] = l[j], l[i]
# print(l)

# # for decscending order
# l=[6,4,8,3,0,2,6,8,5,9]
# for i in range(len(l)):
#     for j in range(i+1, len(l)):
#         if l[i] < l[j]:
#             l[i], l[j] = l[j], l[i]
# print(l)

# a = [2, 4, 8, 3]
# res = 1
# for x in a:
#         res *= x

# print(res)  # Output: 192

# # remove duplicates from list
# a = [1, 2, 3, 4, 5, 2, 3, 1]
# res = []
# for x in a:
#     if x not in res:
#         res.append(x)
# print(res)

# merge 2 lists
# a = [1, 2, 3]   
# b = [4, 5, 6]
# c = [item for item in a+b]
# print(c)

# Position of maximum and minimum element in a list

# a = [3, 5, 7, 2, 8, 1]
# max_index = a.index(max(a))
# min_index = a.index(min(a))
# print("Position of maximum element:", max_index)
# print("Position of minimum element:", min_index)



# a = [123, 456, 789]
# res = []
# for x in a:
#     sum1 = 0;
#     for y in str(x):
#         sum1 =sum1 + int(y)
#     res.append(sum1)  

# print(res)


# l = [6, 4, 8, 3, 0, 2, 6, 8, 5, 9]

# l1 = []

# print(len(l))
# for i in range(len(l)):
#     print(len(l),'11111111111111')
#     a = min(l)
#     l1.append(a)
#     l.remove(a)

# print(l1)
# print(l)

