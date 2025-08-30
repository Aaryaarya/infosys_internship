#!/usr/bin/env python
# coding: utf-8

# In[ ]:


s = input("Enter a string: ")
for ch in s:                  # go character by character
    if ch.isalpha():          # check if it is alphabet (a-z or A-Z)
        print(ch, end="")     # print alphabet in same line
print()  


# In[2]:


s = input("Enter a string: ")
for ch in s:                  # go character by character
    if ch.isupper():          # check if it is uppercase letter
        print(ch, end="")     # print uppercase letter in same line
print()      


# In[1]:


num1 = float(input("first number: "))   # take first number
num2 = float(input("second number: "))  # take second number
op = input("Enter operator (+, -, *, /): ")   # take operator

if op == "+":                                 # if operator is +
    result = num1 + num2                      # add numbers
    print("Result:", result)                  # print result
elif op == "-":                               # if operator is -
    result = num1 - num2                      # subtract numbers
    print("Result:", result)
elif op == "*":                               # if operator is *
    result = num1 * num2                      # multiply numbers
    print("Result:", result)
elif op == "/":                               # if operator is /
    if num2 != 0:                             # check divide by zero
        result = num1 / num2                  # divide numbers
        print("Result:", result)
    else:
        print("Cannot divide by zero")        # error if zero
else:
    print("Invalid operator")                  # if operator not +,-,*,/


# In[ ]:




