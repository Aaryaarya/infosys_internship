# 1. slicing syntax: s[start:end:step]
# 2. start index is included
# 3. end index is excluded (not taken)
# 4. if start is empty -> it means from beginning
# 5. if end is empty -> it means till last
# 6. step means jump, default step = 1
# 7. negative index means counting from right side (-1 = last char)
# 8. step can be negative -> used for reverse




# String Slicing Notes with example "hi ravi"

s = "hi ravi"

# basic slicing - syntax is s[start:end]
# here it take from start index and go till end-1
print(s[0:2])   # Output: hi   (from index 0 to 1 only, index 2 not take)

# if we leave start, by default it start from 0
print(s[:2])    # Output: hi   (same like above, from beginning till index 1)

# if we leave end, it go till last
print(s[3:])    # Output: avi  (start from index 3 and take till end)

# if we leave both start and end, it give full string
print(s[:])     # Output: hi ravi  (whole string)

# slicing with step
# syntax is s[start:end:step]
print(s[0:6:2]) # Output: hra  (take every 2nd character from 0 to 5)

# negative index slicing
print(s[-3:])   # Output: avi (last 3 character from string)
print(s[:-3])   # Output: hi r (from 0 till length-3)

# full string reverse using step -1
print(s[::-1])  # Output: ivar ih (reverse of the string)

# some more example
print(s[1:5])   # Output: i ra (index 1 to 4)
print(s[-5:-2]) # Output: i r  (from index -5 to -3)
