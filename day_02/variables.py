# Day 2: 30 days of Python programming

# Part 1 (1-13)

first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name
country = "USA"
city = "New York"
age = 30
birth_year = 1996
is_married = True
is_true = True
is_light_on = False
is_raining, is_cold = True, False

# Part 2 (1-11)

print("Data Types:", type(first_name), type(last_name), type(full_name), type(country), type(city), type(age), type(birth_year), type(is_married), type(is_true), type(is_light_on), type(is_raining), type(is_cold))
print("First Name Length:", len(first_name))
print("Difference in First and Last Name Lengths:", (len(first_name) - len(last_name)))
num_one = 5
num_two = 4
print("Number One:", num_one, ", Number Two:", num_two)
num_total = num_one + num_two
print("Added:", num_total)
num_total =num_one - num_two
print("Subtracted:", num_total)
num_total = num_one * num_two
print("Multiplied:", num_total)
num_total = num_one / num_two
print("Divided:", num_total)
num_total = num_one % num_two
print("Remainder of Number One divided by Number Two:", num_total)
num_total = num_one ** num_two
print("Number One raised to the power of Number Two:", num_total)
num_total = num_one // num_two
print("Floor Division of Number One by Number Two:", num_total)

# Part 2 cont. (12)

circle_radius = 30

def circle_function():
    print("Circle Radius:", circle_radius)
    area_of_circle = 3.14 * circle_radius ** 2
    print("Area of Circle:", area_of_circle)
    circum_of_circle = 2 * 3.14 * circle_radius
    print("Circumference of Circle:", circum_of_circle)
    print(" ")

circle_function()

circle_radius = float(input("Enter the radius of the circle: "))

circle_function()

# Part 2 cont. (13)

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
country = input("Enter your country: ")
age = input("Enter your age: ")
print("Thanks! This information has been stored successfully.")

# Part 2 cont. (14)

help(input)
