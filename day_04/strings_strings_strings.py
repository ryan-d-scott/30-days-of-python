# (1) Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.
print("~~~#{}~~~".format(1))

string_1 = ['Thirty', 'Days', 'Of', 'Python']
comcat_1 = ' '.join(string_1)
print(comcat_1)

# (2) Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'.
print("~~~#{}~~~".format(2))

string_2 = ['Coding', 'For' , 'All']
comcat_2 = ' '.join(string_2)
print(comcat_2)

# (3) Declare a variable named company and assign it to an initial value "Coding For All".
# (4) Print the variable company using print().
print("~~~#{}-{}~~~".format(3,4))

company = "Coding for All"

print(company)

# (5) Print the length of the company string using len() method and print().
print("~~~#{}~~~".format(5))

print(len(company))

# (6) Change all the characters to uppercase letters using upper() method.
print("~~~#{}~~~".format(6))

print(company.upper())

# (7) Change all the characters to lowercase letters using lower() method.
print("~~~#{}~~~".format(7))

print(company.lower())

# (8) Use capitalize(), title(), swapcase() methods to format the value of the string Coding For All.
print("~~~#{}~~~".format(8))

print(company.capitalize())
print(company.title())
print(company.swapcase())

# (9) Cut(slice) out the first word of Coding For All string.
print("~~~#{}~~~".format(9))

print(company.strip("Coding"))

# (10) Check if Coding For All string contains a word Coding using the method index, find or other methods.
print("~~~#{}~~~".format(10))

print(company, " has the word coding: ", "coding" in company.lower())

# (11) Replace the word coding in the string 'Coding For All' to Python.
print("~~~#{}~~~".format(11))

print(company.replace("Coding", "Python"))

# (12) Change "Python for Everyone" to "Python for All" using the replace method or other methods.
print("~~~#{}~~~".format(12))

num_12 = "Python for Everyone"
num_12_all = num_12.replace("Everyone", "All")
print(num_12_all)

# (13) Split the string 'Coding For All' using space as the separator (split()) 
# (14) "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" split the string at the comma.
# (15) What is the character at index 0 in the string Coding For All.

print("~~~#{}-{}~~~".format(13,15))

num_13 = "Coding For All"
num_13_split = num_13.split(" ")

num_14 = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
num_14_split = num_13.split(",")

print(num_13[0])

# (16) What is the last index of the string Coding For All.
print("~~~#{}~~~".format(16))

print(num_13[-1])

# (17) What character is at index 10 in "Coding For All" string.
print("~~~#{}~~~".format(17))

print(num_13[10])

# (18) Create an acronym or an abbreviation for the name 'Python For Everyone'.
print("~~~#{}~~~".format(18))

num_19 = num_12.upper()
num_19 = num_19[0] + num_19[7] + num_19[11]
print(num_19)

# (19) Create an acronym or an abbreviation for the name 'Coding For All'.
print("~~~#{}~~~".format(19))

num_20 = num_13.upper()
num_20 = num_20[0] + num_20[7] + num_20[11]
print(num_20)