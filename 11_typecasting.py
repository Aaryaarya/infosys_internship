# Day 2 - Type Casting / Conversion / Coercion

# Type casting → convert one type to another manually
# str(), int(), float()

x = "100"
print(int(x) + 50)   # 150 → string "100" to int

y = 50
print("marks = " + str(y))  # marks = 50 → int to string

a = "11"
b = "11"
print(int(a) + int(b))   # 22

print(int("10") + int("10") + int("10"))  # 30

print(str(10) + str(20))  # 1020 → int to string for concat

# Coercion → automatic conversion by python
print(10 + 3.5)  # 13.5 → int 10 converted to float automatically
print("hello" + str(5))  # hello5 → number to string automatically if we use str()

#  Errors
# print("abc" + 10)  # TypeError
# print(int("abc"))  # ValueError → can't convert non-number string to int

# More examples
f = 3.14
print(int(f))   # 3 → float to int, decimal part removed

n = 7
print(float(n))  # 7.0 → int to float
