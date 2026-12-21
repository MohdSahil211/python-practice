import module_1 as mx
import platform
import math

print(dir(math))
help(math.sqrt)

mx.greeting(", Jonathan")

a = mx.person1["age"]
print(a)


# x = platform.system()
# print(x)
# x = dir(platform)
# print(x)

from module_1 import person1

print (person1["country"])
