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