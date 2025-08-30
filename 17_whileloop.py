# While loop notes 
# syntax is like


# initialization
# while condition:
#     code
#     updation
# loop run till condition true

# printing hello world 5 times
count = 0
while count < 5:
    print("Hello World")
    count = count + 1
# here loop start from 0 then check condition count < 5
# print hello world then increase count
# when count reach 5 condition false then loop stop

# printing numbers from 1 to 5
i = 1
while i <= 5:
    print(i)
    i = i + 1
# here loop start at 1
# run till i <= 5
# output will be 1 2 3 4 5

# printing numbers from 10 to 1 reverse
j = 10
while j >= 1:
    print(j)
    j = j - 1
# here start at 10
# each time decrease by 1
# loop stop when j smaller than 1

# sum of first n numbers
n = int(input("Enter n: "))
s = 0
k = 1
while k <= n:
    s = s + k
    k = k + 1
print("Sum is", s)
# here we add from 1 to n
# if n=5 then sum = 15

# factorial of number
n = int(input("Enter number: "))
fact = 1
a = 1
while a <= n:
    fact = fact * a
    a = a + 1
print("Factorial is", fact)
# factorial means multiply 1*2*3...n
# if n=5 result 120

# printing even numbers upto n
n = int(input("Enter n: "))
x = 2
while x <= n:
    print(x)
    x = x + 2
# loop start from 2 then increase by 2
# only even numbers come

# printing odd numbers upto n
n = int(input("Enter n: "))
y = 1
while y <= n:
    print(y)
    y = y + 2
# loop start from 1 then increase by 2
# only odd numbers come

# multiplication table of given number
num = int(input("Enter number: "))
m = 1
while m <= 10:
    print(num, "x", m, "=", num*m)
    m = m + 1
# this print 10 times table for that number

# printing each character in string
word = "python"
z = 0
while z < len(word):
    print(word[z])
    z = z + 1
# loop run till length of string
# each time print one character

# break statement inside while
p = 1
while p <= 10:
    if p == 5:
        break
    print(p)
    p = p + 1
# here loop will stop when p==5
# output only 1 2 3 4

# continue statement inside while
q = 0
while q < 10:
    q = q + 1
    if q == 5:
        continue
    print(q)
# here loop skip when q==5
# output 1 2 3 4 6 7 8 9 10

# infinite loop with break
r = 1
while True:
    print("Loop run", r)
    if r == 3:
        break
    r = r + 1
# this loop is infinite because condition True
# but we put break when r==3 so it stop there

# reverse digits of number
num = int(input("Enter number: "))
rev = 0
while num > 0:
    rem = num % 10
    rev = rev*10 + rem
    num = num // 10
print("Reverse is", rev)
# here take last digit using mod 10
# then build reverse number

# sum of digits of number
num = int(input("Enter number: "))
digit_sum = 0
while num > 0:
    digit_sum = digit_sum + (num % 10)
    num = num // 10
print("Digit sum is", digit_sum)
# example if num=123 then result=6

# check palindrome number
num = int(input("Enter number: "))
temp = num
rev = 0
while num > 0:
    rev = rev*10 + (num % 10)
    num = num // 10
if temp == rev:
    print("Palindrome")
else:
    print("Not Palindrome")
# palindrome means same forward and backward

# print fibonacci series upto n terms
n = int(input("Enter n: "))
a, b = 0, 1
count = 0
while count < n:
    print(a)
    c = a + b
    a = b
    b = c
    count = count + 1
# fibonacci series is 0 1 1 2 3 5 8 ...

# guess the number game
secret = 7
guess = 0
while guess != secret:
    guess = int(input("Guess number: "))
    if guess == secret:
        print("Correct")
    else:
        print("Wrong try again")
# loop run till correct number given

# nested while loop
i = 1
while i <= 3:
    j = 1
    while j <= 3:
        print(i, j)
        j = j + 1
    i = i + 1
# here inside loop runs multiple times for each i
# output is pairs of i and j

# counting digits in number
num = int(input("Enter number: "))
count = 0
while num > 0:
    num = num // 10
    count = count + 1
print("Digits:", count)
# count how many digits in number
