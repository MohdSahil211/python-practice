# import pandas as pd

# # 1. From a dictionary of lists (keys = column names)
# df1 = pd.DataFrame({
#     "name":  ["Amit", "Riya", "Neha"],
#     "marks": [85, 92, 78]
# })

# myvar = pd.Series(df1['marks'])

# print(myvar[0]) 

# 2. From a list of dictionaries (very common with JSON / API data!)
# df2 = pd.DataFrame([
#     {"name": "Amit", "marks": 85},
#     {"name": "Riya", "marks": 92}
# ])

# print(df1)

# import pandas

# mydataset = {
#   'cars': ["BMW", "Volvo", "Ford"],
#   'passings': [3, 7, 2]
# }

# myvar = pandas.DataFrame(mydataset)

# print(myvar)

# Alias---------------
# import pandas as pd

# mydataset = {
#   'cars': ["BMW", "Volvo", "Ford"],
#   'passings': [3, 7, 2]
# }

# myvar = pd.DataFrame(mydataset)

# print(myvar)

# find version------------
# import pandas as pd

# print(pd.__version__)

# Create your own labels:

# import pandas as pd

# a = [1, 7, 2]

# myvar = pd.Series(a, index = ["x", "y", "z"])

# print(myvar)

# Loc Row
# import pandas as pd

# data = {
#   "calories": [420, 380, 390],
#   "duration": [50, 40, 45]
# }

#load data into a DataFrame object:
# df = pd.DataFrame(data)

# print(df.loc[[0, 1]])

# Locate Column
# import pandas as pd

# data = {
#   "calories": [420, 380, 390],
#   "duration": [50, 40, 45]
# }

# #load data into a DataFrame object:---------------
# df = pd.DataFrame(data)

# print(df["calories"])

# MAX Rows------------
# import pandas as pd
# pd.options.display.max_rows = 9999

# df = pd.read_csv('data.csv')

# print(df)

# print(pd.options.display.max_rows)

# JSON-------------
# import pandas as pd

# data = {
#   "Duration":{
#     "0":60,
#     "1":60,
#     "2":60,
#     "3":45,
#     "4":45,
#     "5":60
#   },
#   "Pulse":{
#     "0":110,
#     "1":117,
#     "2":103,
#     "3":109,
#     "4":117,
#     "5":102
#   },
#   "Maxpulse":{
#     "0":130,
#     "1":145,
#     "2":135,
#     "3":175,
#     "4":148,
#     "5":127
#   },
#   "Calories":{
#     "0":409,
#     "1":479,
#     "2":340,
#     "3":282,
#     "4":406,
#     "5":300
#   }
# }

# df = pd.DataFrame(data)

# print(df) 

# writing a CSV file
# import pandas as pd

# data = {
#   "name": ["Emil", "Tobias", "Linus"],
#   "age": [32, 28, 45]
# }

# df = pd.DataFrame(data)

# df.to_csv("people.csv")
# # print(df.to_csv())
# print(df.to_csv(index=False)) #removes the index in the output

# Head Tail Info
# import pandas as pd

# df = pd.read_csv('data.csv')

# print(df.head(10))
# print(df.tail(10))
# df.info()

# Statics---------
# Describe the Data----------------
# import pandas as pd

# df = pd.read_csv('data.csv')

# print(df.describe())

#UNIQUE-------------
# Return the different durations:
# import pandas as pd

# df = pd.read_csv('data.csv')

# print(df["Duration"].unique())
# #nunique  Return the number of different durations:------------
# print(df["Duration"].unique())
