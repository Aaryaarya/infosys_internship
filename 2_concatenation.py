# Day 2 - Concatenation, Type Casting, Type Conversion, Indexing

# ===============================
# Concatenation
# ===============================
# Concatenation  joining strings together to make new string
# eg: "hello" + "world" → "helloworld"

# Basic string concatenation
print("hello" + " " + "world")  # hello world
print("python" + "arya")            # pythonarya

# Concatenating variables
name = "Arya"
place = "Kerala"
print(name + " is from " + place)  # Arya is from Kerala

# Concatenating number with string
age = 21
#  Wrong → TypeError
# print("Age = " + age)

#  Correct  convert number to string using str()
print("Age = " + str(age))  # Age = 21

# Repeat string using * operator
word = "ha"
print(word * 3)  # hahaha

# Using input values
fname = input("Enter first name: ")  # eg: Ravi
lname = input("Enter last name: ")   # eg: Kumar
print("Full name: " + fname + " " + lname)  # Full name: Ravi Kumar

# Type Casting / Type Conversion

# → change one type to another
# - str() - convert to string
# - int() - convert to integer
# - float() - convert to decimal number

# String + integer (error)
# print("123" + 1)  #  TypeError

# Correct way
print("123" + str(1))  # 1231

# Integer addition from string
print(int("11") + int("11"))           # 22
print(int("11") + int("11") + int("11")) # 33
print(int("10") + int("10"))           # 20
print(int("10") + int("10") + int("10")) # 30

# Another examples
x = "50"
y = "20"
print(int(x) + int(y))  # 70
print(str(x) + str(y))  # 5020

# Mixing string and int examples

# print("Marks = " + 50)   # TypeError
# print("Number = " + 10 + 5)  # TypeError


# ===============================
# Indexing (access character)
# String has positions - index
# Start from 0 to n-1
# Can use negative index - from end

name = "ravi"
print(name[0])   # r
print(name[1])   # a
print(name[2])   # v
print(name[3])   # i
print(name[-1])  # i
print(name[-2])  # v

# Error if index out of range
# print(name[10])  

# ===============================
# len() function
# ===============================
# Gives number of characters in string
word = "python"
print(len(word))   # 6

# Concatenating multiple variables
fname = "Arya"
lname = "Shree"
age = 21
city = "Kochi"

print(fname + " " + lname + " is " + str(age) + " yrs old from " + city)
# Arya Shree is 21 yrs old from Kochi

# Using input and concat
name = input("Enter your name: ")  # Arya
age = int(input("Enter your age: "))  # 21
print(name + " is " + str(age) + " yrs old")

# Multiple repetition
print("Hello! " * 5)  # Hello! Hello! Hello! Hello! Hello!
