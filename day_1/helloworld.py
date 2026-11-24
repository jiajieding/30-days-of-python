#day 1 exercise of python

# 2. operations
print(3+4) # addition(+)
print(3-4) # subtraction(-)
print(3*4) # multiplication(*)
print(3/4) # division(/)
print(3**4) # exponential(**)
print(3//4) # Floor division operator(//)

# 3.write strings
print('jiajie') # string
print('ding') # string
print('malaysia') # string
print('i am enjoying 30 days of python') # string

# 4. check data types
print(type(10)) #int
print(type(9.8)) #float
print(type(3.14)) #float
print(type(4 - 4j)) #complex
print(type(['Asabeneh', 'Python', 'Finland'])) #list
print(type('jiajie')) #string
print(type('ding')) #string
print(type('malaysia')) #string
print(type((2, 3))) # tuple


# exercise 3
# Euclidean distance
import math

x1, y1 = 2, 3
x2, y2 = 10, 8

distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

print("Euclidean distance =", distance)

# additional data types
# Integer
age = 21

# Float
height = 1.60

# Complex
number = 3 + 4j

# String
name = "Jiajie"

# Boolean
is_student = True

# List
fruits = ["apple", "banana", "orange"]

# Tuple
coordinates = (2, 3)

# Set 
numbers = {1, 2, 3, 4}

# Dictionary declacration
student = {
    "name": "Jiajie",
    "age": 21
}