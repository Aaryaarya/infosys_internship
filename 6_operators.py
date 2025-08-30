# COMPARISON OPERATORS
# check if two things are same or bigger or smaller
#suppose lets take
a=10
b=4
print(a == b)  # False → is a same as b? No
print(a != b)  # True → is a not same as b? Yes
print(a > b)   # True → is a bigger than b? Yes
print(a < b)   # False → is a smaller than b? No
print(a >= 10) # True → is a bigger or same as 10? Yes
print(b <= 3)  # True → is b smaller or same as 3? Yes


# LOGICAL OPERATORS
# check more than one thing together

x = True
y = False

print(x and y)  # False → both must be True, here one is False
print(x or y)   # True → any one True is enough
print(not x)    # False → not means opposite of x


# BITWISE OPERATORS
# do magic on numbers in binary (0s and 1s)

x = 5  # binary 101
y = 3  # binary 011

print(x & y)  # 1 → AND, only 1+1 = 1, else 0
print(x | y)  # 7 → OR, if one is 1 then 1
print(x ^ y)  # 6 → XOR, only 1+0 or 0+1 = 1
print(~x)     # -6 → flip all bits
print(x << 1) # 10 → shift left 1, multiply by 2
print(x >> 1) # 2 → shift right 1, divide by 2


# MEMBERSHIP OPERATORS
# check if something is inside a group

list1 = [1, 2, 3]

print(2 in list1)     # True → 2 is in the list
print(5 not in list1) # True → 5 is not in the list


# IDENTITY OPERATORS
# check if two things are actually the same thing

a1 = [1, 2]
b1 = a1
c1 = [1, 2]

print(a1 is b1)     # True → b1 is same thing as a1
print(a1 is c1)     # False → c1 looks same but is not same thing
print(a1 is not c1) # True → a1 and c1 are not same thing
