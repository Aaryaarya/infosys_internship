# ASSIGNMENT OPERATORS
# = , += , -= , *= , /= , //= , **= , %=

# =  → assign value to variable
a = 5
print(a)  # 5 → a stores 5, now a means 5

# +=  → add value to variable 

a += 2  # a = a + 2
print(a)  # 7 → we added 2 to a, a becomes 7

# -=  → subtract value from variable and store back
a -= 3  # a = a - 3
print(a)  # 4 → we subtracted 3 from a, now a is 4

# *=  → multiply variable by value and store back
a *= 2  # a = a * 2
print(a)  # 8 → a multiplied by 2, now a is 8

# /=  → divide variable by value and store back (result float)
a /= 4  # a = a / 4
print(a)  # 2.0 → a divided by 4, result is 2.0

# //=  → floor division and store back
b = 9
b //= 2  # b = b // 2
print(b)  # 4 → 9 divided by 2 = 4.5 but floor division gives 4

# %=  → remainder after division
c = 10
c %= 3  # c = c % 3
print(c)  # 1 → 10 divided by 3 leaves remainder 1

# **=  → power and store back
d = 2
d **= 3  # d = d ** 3
print(d)  # 8 → 2 power 3 = 2*2*2 = 8

# extra examples
x = 5
x += 10
print(x)  # 15 → added 10 to x, now x is 15

y = 20
y -= 5
print(y)  # 15 → subtracted 5 from y, y becomes 15

z = 3
z *= 4
print(z)  # 12 → z multiplied by 4, now z is 12

p = 10
p /= 2
print(p)  # 5.0 → divided p by 2, result 5.0

q = 15
q //= 4
print(q)  # 3 → floor division, result 3

r = 7
r %= 3
print(r)  # 1 → remainder of 7/3 is 1

s = 2
s **= 4
print(s)  # 16 → 2 power 4 = 16
