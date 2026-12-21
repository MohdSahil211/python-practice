# import numpy as np

# # 1D: 3 subject marks for 1 student
# a1 = np.array([80, 85, 90])
# print(a1.shape, a1.ndim)   # (3,)  1
# print(a1[1])               # 85

# # 2D: 2 students x 3 subjects (rows, cols)
# a2 = np.array([
#     [80, 85, 90],   # Row 0 (Student 0)
#     [70, 75, 88]    # Row 1 (Student 1)
# ])
# print(a2.shape, a2.ndim)   # (2, 3)  2
# print(a2[1, 2])            # 88 (row 1, col 2)

# # 3D: 2 classes x 2 students x 3 subjects (page, row, col)
# a3 = np.array([
#     [[80, 85, 90], [70, 75, 88]],   # Page 0 (Class 0)
#     [[60, 65, 72], [91, 94, 98]]    # Page 1 (Class 1)
# ])
# print(a3.shape, a3.ndim)   # (2, 2, 3)  3
# print(a3[1, 0, 2])         # 72 (Class 1, Student 0, Subject 2)

# Arithmetic 1d array
# import numpy as np

# a = np.array([10, 20, 30])
# b = np.array([1, 2, 3])

# print(a + 5)     # [15, 25, 35]     (scalar applied to every item)
# print(a + b)     # [11, 22, 33]     (same position added)
# print(a - b)     # [ 9, 18, 27]
# print(a * b)     # [10, 40, 90]     (element-wise multiply)
# print(a / b)     # [10., 10., 10.]  (always returns float)
# print(a ** 2)    # [100, 400, 900]  (power)
# print(a @ b)     # 140              (dot product: 10*1 + 20*2 + 30*3)

# 2. Arithmetic on 2D Arrays
# x = np.array([[1, 2],
#               [3, 4]])
# y = np.array([[10, 20],
#               [30, 40]])

# print(x + y)
# # [[11, 22],
# #  [33, 44]]

# print(x * y)             # Element-wise multiply
# # [[10,  40],
# #  [90, 160]]

# print(x @ y)             # True matrix multiplication!
# # [[ 70, 100],
# #  [150, 220]]

# # Broadcasting: 1D array added to every row
# print(x + np.array([100, 200]))
# # [[101, 202],
# #  [103, 204]]

# Arithmetic on 3D Arrays
# c = np.array([
#     [[1, 2], [3, 4]],    # Page 0
#     [[5, 6], [7, 8]]     # Page 1
# ])   # shape: (2, 2, 2)

# # Scalar arithmetic applies to ALL pages, rows, and columns
# print(c * 10)
# # [[[10, 20], [30, 40]],
# #  [[50, 60], [70, 80]]]

# # Broadcasting: 2D array added to BOTH pages automatically
# bonus = np.array([[10, 10],
#                   [20, 20]])
# print(c + bonus)
# # [[[11, 12], [23, 24]],
# #  [[15, 16], [27, 28]]]

# # Summing across pages (axis=0 collapses Page 0 + Page 1)
# print(c.sum(axis=0))
# # [[ 6,  8],
# #  [10, 12]]

import pandas as pd

# 1. From a dictionary of lists (keys = column names)
df1 = pd.DataFrame({
    "name":  ["Amit", "Riya", "Neha"],
    "marks": [85, 92, 78]
})

myvar = pd.Series(df1['marks'])

print(myvar[0]) 

# 2. From a list of dictionaries (very common with JSON / API data!)
# df2 = pd.DataFrame([
#     {"name": "Amit", "marks": 85},
#     {"name": "Riya", "marks": 92}
# ])

print(df1)

a=10