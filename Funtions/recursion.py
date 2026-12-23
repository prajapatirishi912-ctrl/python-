
def square(a):
    print(a*a)
    a+=1
    if a<20:
        square(a)
    
square(1)


# find factorial of number using recursion:
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(5))