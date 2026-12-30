# Day 3: 30 days of Python programming

# (1-3)
age = int(1)
height = float(2.3)
complex_number = complex(4 + 5j)

# (4)

triangle_base = input("Enter the base of the triangle: ")
triangle_height = input("Enter the height of the triangle: ")
triangle_area = 0.5 * float(triangle_base) * float(triangle_height)
print("Area of the triangle:", triangle_area)
print(" ")

# (5)

triangle_side_a = input("Enter the first side of the triangle: ")
triangle_side_b = input("Enter the second side of the triangle: ")
triangle_side_c = input("Enter the third side of the triangle: ")
triangle_perimeter = float(triangle_side_a) + float(triangle_side_b) + float(triangle_side_c)
print("Perimeter of the triangle:", triangle_perimeter)
print(" ")

# (6)

rectangle_length = input("Enter the length of the rectangle: ")
rectangle_width = input("Enter the width of the rectangle: ")
rectangle_area = float(rectangle_length) * float(rectangle_width)
print("Area of the rectangle:", rectangle_area)
rectangle_perimeter = 2 * (float(rectangle_length) + float(rectangle_width))
print("Perimeter of the rectangle:", rectangle_perimeter)
print(" ")

# (7)

circle_radius = input("Enter the radius of the circle: ")
circle_area = 3.14 * float(circle_radius) ** 2
print("Area of the circle:", circle_area)
circle_circum = 2 * 3.14 * float(circle_radius)
print("Circumference of the circle:", circle_circum)
print(" ")

# (8) Calculate the slope, x-intercept and y-intercept of y = 2x -2
print("___ #8 ___")

# I was not sure how to apply Python to solve this problem based on the lesson. I researched other ways in python to take a string of information and process it into variables.
# Using the .split() and .replace() methods I am able to extract the values of m and b from the given equation. 
# y = 2x - 2
# Find the slope(m), x intercept(x), and y intercept(b). 


equation = "y = 2x - 2"

def find_mxb(equation):
    right_side = equation.replace(" ", "").split("=")[1] # We are removing the spaces from the string input, and splitting it into a list of y, 2x-2. Then, we want the second part of the list, so we use [1] to reference it in the list. [0] would be y.
    number_8_slope = float(right_side.split("x")[0]) # Splitting 2x-2 into 2 and -2, the first part is the slope (m)
    number_8_b = right_side.split("x")[1] # The second part is the y-intercept (b)
    number_8_x = ((-1 * float (number_8_b)) / float(number_8_slope)) # now to solve where 0 = 2x - 2
    print("Slope: ", float(number_8_slope))
    print("Y-intercept: ", float(number_8_b))
    print("X-intercept: ", float(number_8_x))
    return number_8_slope, number_8_b, number_8_x

find_mxb(equation)

equation = input("Enter a new equation as y = mx + b: ")

number_8_slope, number_8_b, number_8_x = find_mxb(equation)

# (9) Slope is (m = y2-y1/x2-x1). Find the slope and Euclidean distance between point (2, 2) and point (6,10)
print("___ #9 ___")

number_9_input = ("(2,2) and (6,10)")
coords_set_1 = number_9_input.replace(" ","").replace("(","").replace(")","").split("and")[0] # 2,2
coords_set_2 = number_9_input.replace(" ","").replace("(","").replace(")","").split("and")[1] # 6,10
x1 = coords_set_1.split(",")[0]
x2 = coords_set_2.split(",")[0]
y1 = coords_set_1.split(",")[1]
y2 = coords_set_2.split(",")[1]
number_9_slope = ((float(y2) - float(y1)) / (float(x2) - float(x1)))

print("Slope: ", number_9_slope)
number_9_distance = ((float(x1) - float(x2))**2 + (float(y1) - float(y2))**2)**0.5 # Taken from Day_01 exercise, modified to be floats instead of ints.
print("Distance: ", number_9_distance)

# (10) Compare the slopes in tasks 8 and 9
print("___ #10 ___")

print("Question #8 has a slope of ", number_8_slope, ", where #9 has a slope of ", number_9_slope)
if number_8_slope == number_9_slope:
    print("Both slopes are equal.")
else:
    print("The slopes are not equal")

# (11) Calculate the value of y (y = x^2 + 6x + 9). Try to use different x values and figure out at what x value y is going to be 0.
print("___ #11 ___")

num_11_solved = False
num_11_x = 0 #trying X values starting at 0.

while num_11_solved == False and -100 <= num_11_x <= 100: 
    num_11_y = int((num_11_x**2) + (6*num_11_x) + 9)
    if num_11_y == 0:
        print("Y = 0 when X = ", num_11_x)
        num_11_solved = True
    else:
        print("Answer was not ", num_11_x, ". Y = ", num_11_y, ". Trying another X value.")
        num_11_x = num_11_x - 1
    continue

# (12) Find the length of 'python' and 'dragon' and make a falsy comparison statement.
print("___ #12 ___")

num_12_len_python = len("python")
num_12_len_dragon = len("dragon")
print(num_12_len_python != num_12_len_dragon)

# (13) Use and operator to check if 'on' is found in both 'python' and 'dragon'
print("___ #13 ___")

num_13_python_contains_on = ("on" in "python")
num_13_dragon_contains_on = ("on" in "dragon")

if num_13_python_contains_on == True and num_13_dragon_contains_on == True:
    print('Both python and dragon contain "on".')
else:
    print("no luck, sry.")

# (14) Use in operator to check if jargon is in the sentence. "I hope this course is not full of jargon."
print("___ #14 ___")

print("I hope this course is not full of jargon.", "jargon" in "I hope this course is not full of jargon.")

# (15) There is no 'on' in both dragon and python. (speaking of jargon... sheesh.)
print("___ #15 ___")

print("There is no 'on' in both dragon and python.", "on" not in "dragon" and "on" not in "python")

# (16) Find the length of the text python and convert the value to float and convert it to string
print("___16___")

num_16_len_python = len("python")
print(num_16_len_python, ", ", type(num_16_len_python))
num_16_float = float(num_16_len_python)
print (num_16_float, ", ", type(num_16_float))
num_16_string = str(num_16_float)
print (num_16_string, ", ", type(num_16_string))

# (17) Check if a number is even or odd using % 2 and checking if the remainder is == 0
print("___17___")

num_17_input = input("Input a number to check if it is even or odd: ")
num_17_input = float(num_17_input)

num_17_outcome = num_17_input % 2

if num_17_outcome == 0:
    print("Your number is even!")
else:
    print("Your number is odd!")

# (18) Check if the floor division of 7 by 3 is equal to the int converted value of 2.7
print("___18___")

num_18_floor = 7 % 3
num_18_no_int = 2.7
num_18_int = int(num_18_no_int)
print(num_18_floor == num_18_int, num_18_floor, num_18_int)

# (19) Check if type of '10' is equal to type of 10
print("___19___")

print(type(10) == type('10'))

# (20) Check if int('9.8') is equal to 10
print("___20___")

print(int(float('9.8')) == 10)

# (21) Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?
print("___21___")

hours_21 = int(input("Enter hours: "))
rate_21 = int(input("Enter rate per hour: "))
print("Your weekly earning is: ", hours_21 * rate_21, " dollars.")

# (22) Write a script that prompts the user to enter number of years. Calculate the number of seconds a person can live. Assume a person can live hundred years
print("___22___")

years_22 = int(input("Enter number of years you have lived: "))
print("You have lived for ", years_22 * 31536000, " seconds.")

# (23) Write a Python script that displays the following table
# 1 1 1 1 1
# 2 1 2 4 8
# 3 1 3 9 27
# 4 1 4 16 64
# 5 1 5 25 125
print("___23___")

list_23 = [1,1,1,1,1,2,1,2,4,8,3,1,3,9,27,4,1,4,16,64,5,1,5,25,125]
list_23.reverse()

while len(list_23) != 0:
    print(list_23.pop(), list_23.pop(), list_23.pop(), list_23.pop(), list_23.pop())
    
# I realized only later I didn't need to take the actual table as an input, just that it needed to be displayed. oh well.