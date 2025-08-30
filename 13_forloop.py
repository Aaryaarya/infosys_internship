#FOR loop  


# syntax of for loop
# for variable in range(start, stop, step):
#     block of code

# start -> from where loop begin
# stop  -> loop run till stop-1
# step  -> how much it should increase (default 1)


# 1 : print hello world 10 times
for i in range(10):
    # here loop start from 0 to 9 (10-1)
    # total 10 times it run
    # i is taking values 0,1,2...9
    print("Hello World")   # print each time

#  2 : print numbers from 1 to 10
for i in range(1, 11):  # loop 1 to 10
    # range stop is 11, so last number will be 10
    print(i)

#  3 : print each letter in word "Python"
word = "Python"
for ch in word:
    # here ch is each character in word
    print(ch)

#  4 : multiplication table of 2
for i in range(1, 11):
    # here i goes from 1 to 10
    print("2 x", i, "=", 2 * i)

# Program : sum of first N numbers

# take input from user
n = int(input("Enter a number: "))   # example if i type 5

# variable to hold sum
total = 0    

# loop from 1 to n (include n)
for i in range(1, n+1):   # if n=5, loop run 1,2,3,4,5
    total = total + i     # add each number to total

# after loop, total will have sum
print("Sum of first", n, "numbers is:", total)

# Example: if i enter 5
# loop run 1+2+3+4+5 = 15
# so output = 15
#