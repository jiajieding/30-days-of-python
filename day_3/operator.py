# day 3 assignment operator, arithmetic operations & comparison operators & logical operators 
# 1,2,3
age = 21
height = 1.60
variable = 1j

# 4. calculate area of a triangle
base = input('Enter base: ')
base = float(base)
height = input('Enter height: ')
height = float(height)
area_of_triangle = 0.5 * base * height
area_of_triangle = float(area_of_triangle)

print('Area of triangle is: ', area_of_triangle)

# 5. calculate perimeter of a triangle
side_a = input ('Enter side a: ')
side_a = float(side_a)
side_b = input ('Enter side b: ')
side_b = float(side_b)
side_c = input ('Enter side c: ')
side_c = float(side_c)
perimeter_of_triangle = side_a + side_b + side_c
print('Perimeter of triangle is: ', perimeter_of_triangle)

# 6. Prompt the user to enter length and width of a rectangle and calculate area and perimeter of rectangle
length = float(input('Enter the length of rectangle:'))
width = float(input('Enter the width of rectangle:'))

area = length * width
perimeter = 2 * (length + width)

print ('Area of rectangle:', area)
print ('Perimeter of rectangle:', perimeter)

# 7. get radius of a circle and calculate area and circumference
radius = float(input('Enter the radius of a circle:'))

area_of_circle = 3.14 * radius ** 2
circumference = 2 * 3.14 * radius

print ('Area of circle:', area_of_circle)
print ('Circumference of circle:', circumference)

# 8. Calculate the slope, x-intercept and y-intercept of y = 2x -2 看不懂
# Standard arithmetic approach (for y = mx + b)
m = 2
b = -2

x_intercept = -b / m
y_intercept = b

print(f"Slope: {m}")
print(f"x-intercept: ({x_intercept}, 0)")
print(f"y-intercept: (0, {y_intercept})")

# 9. Slope between two points (2, 2) and (6, 10)看不懂
import math

# Define the coordinates
x1, y1 = 2, 2
x2, y2 = 6, 10

# Calculate slope: m = (y2 - y1) / (x2 - x1)
slope = (y2 - y1) / (x2 - x1)

# Calculate Euclidean distance
distance = math.dist((x1, y1), (x2, y2))
# Alternative manual formula: math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

print(f"Slope: {slope}")  # Output: 2.0
print(f"Distance: {distance:.2f}")  # Output: 8.94


#10. Compare the slopes in tasks 8 and 9.
# Slope from task 8
slope_task_8 = 2

# Slope from task 9
slope_task_9 = (y2 - y1) / (x2 - x1)

# Compare slopes
if slope_task_8 == slope_task_9:
    print("The slopes are equal.")
else:
    print("The slopes are not equal.")

#11. Calculate the value of y (y = x^2 + 6x + 9). Try to use different x values and figure out at what x value y is going to be 0.
#不会做
# Coefficients
a = 1
b = 6
c = 9

# Calculate the discriminant
discriminant = b**2 - 4*a*c

# Check if roots are real or complex
if discriminant >= 0:
    # Calculate real roots
    root_1 = (-b + (discriminant)**0.5) / (2*a)
    root_2 = (-b - (discriminant)**0.5) / (2*a)
    print(f"Root 1: {root_1}")
    print(f"Root 2: {root_2}")
else:
    # Calculate complex roots
    real_part = -b / (2*a)
    imaginary_part = ((-discriminant)**0.5) / (2*a)
    root_1 = complex(real_part, imaginary_part)
    root_2 = complex(real_part, -imaginary_part)
    print(f"Root 1: {root_1}")
    print(f"Root 2: {root_2}")

# 12. Find the length of 'python' and 'dragon' and make a falsy comparison statement.

string1 = 'python'
string2 = 'dragon'

length1 = len(string1)
length2 = len(string2)

# Falsy comparison statement
if length1 != length2:
    print(f"The lengths of '{string1}' and '{string2}' are not equal.")
else: 
    print(f"The lengths of '{string1}' and '{string2}' are equal.")
    
# 13.Check if 'on' is found in both strings
contains_on = 'on' in string1 and 'on' in string2

if contains_on:
    print(f"'on' is found in both strings: {contains_on}")
else:
    print(f"'on' is not found in both strings: {contains_on}")
    
#14. I hope this course is not full of jargon. Use in operator to check if jargon is in the sentence.
# Sentence
sentence = "I hope this course is not full of jargon."

contains_jargon = 'jargon' in sentence

if contains_jargon:
    print(f"'jargon' is found in the sentence: {contains_jargon}")
else:
    print(f"'jargon' is not found in the sentence: {contains_jargon}")
    
#15. is on found in both python and dragon
contains_on_both = 'on' in string1 and 'on' in string2

print(f"is 'on' found in both 'python' and 'dragon'? {contains_on_both}")

#16.
text = 'python'

text_length = len(text)

length_as_float = float(text_length)

length_as_string = str(length_as_float)

print(f" Length of '{text}': {text_length}")
print(f" Length as float: {length_as_float}")
print(f"Length as string: {length_as_string}")

#17.
def is_even(number):
    return number % 2 == 0 

num = 6

if is_even(num):
    print(f"{num} is even")

else:
    print(f"{num} is not even")
    
#18.

result_comparison = 7 // 3 == int(2.7)

print(f"is floor division of 7 by 3 is equal to the int converted to value of 2.7? {result_comparison}")

#19.
type_comparison = type('10') == type(10)

print(f"is type of '10' equal to type of 10 {type_comparison}")

#20. 
try:
    converted_value = int(float('9.8'))
    result_comparison = converted_value == 10
    print(f"is int('9.8') equal to 10 ? {result_comparison}")
except ValueError:
    ('Conversion to int failed due to Value Error')
    
#21.
