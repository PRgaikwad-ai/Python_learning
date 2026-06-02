# Day 30 Recursion in python
# factorial(7) = 7*6*5*4*3*2*1
# factorial(6) = 6*5*4*3*2*1
# factorial(5) = 5*4*3*2*1
# factorial(4) = 4*3*2*1
# factorial(3) = 3*2*1
# factorial(2) = 2*1
# factorial(1) = 1
# factoril(n) = n factorial(n-1) (create a formula for factorial)
n = int(input("Enter the value of n: "))
def factorial(n):
    if (n==0 or n==1):
        return 1
    else:
        return n*factorial(n-1)
print(factorial(n))

# write a program to print to print fibonacci sequence
p = int(input("Enter the number for Fibonacci Sequence: "))
def fib(n):
    if (n==0):
        return 0
    elif(n==1):
        return 1
    else:
        return fib(n-1)+fib(n-2) 
for i in range(p):
    print(fib(i), end=", ")

# Another one program
p = int(input("Enter any numbber: "))
def fib(n):
    if (n==0):
        return 0
    elif(n==1):
        return 1
    else:
        return fib(n-1)+1
for i in range(p):
    print(fib(i), end=", ")
