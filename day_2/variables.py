print('Day 2: 30 Days of python programming')

#declare variables
first_name = 'Jiajie'
last_name = 'Ding'
full_name = 'ding jia jie'
country = 'Malaysia'
city = 'Kuala Lumpur'
age = 21                  #integer
year = 2005
is_married = False
is_true = True
is_light_on = True
study_in, is_working = 'UTeM', False

#check data types 
print(type(first_name)) # str
print(type(last_name)) # str
print(type(full_name)) # str
print(type(country)) # str
print(type(city)) # str
print(type(age)) # int
print(type(year)) # int
print(type(is_married)) # bool
print(type(is_true)) # bool
print(type(is_light_on)) # bool
print(type(study_in)) # str
print(type(is_working)) # bool

#check length of string
print(len(first_name)) # 6
print('compare the length of first name and last name :')
print(len(last_name)) # 4

#check arithmetic operations
num_one = 5
num_two = 4
total = num_one + num_two
difference = num_one - num_two
product = num_one * num_two
division = num_one / num_two
remainder = num_one % num_two
exp = num_one ** num_two
floor_division = num_one // num_two


#calculate area of a circle and circumference of a circle
radius_of_a_circle = input('Enter radius of a circle: ')
radius_of_a_circle = float(radius_of_a_circle)

area_of_a_circle = 3.14 * radius_of_a_circle ** 2      #area of a circle = pi * r ** 2
circum_of_circle = 2 * 3.14 * radius_of_a_circle       #circumference of a circle = 2 * pi * r

print('Area of a circle:', area_of_a_circle)
print('Circumference of a circle:', circum_of_circle)


#built-in input function
first_name = input('Enter your first name: ')
last_name = input('Enter your last name: ')
country = input('Enter your country: ')
age = input('Enter your age: ')

print('Your first name is:', first_name)
print('Your last name is:', last_name)
print('You are from:', country)
print('Your age is:', age)