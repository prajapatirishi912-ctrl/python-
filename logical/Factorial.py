number = 10
fact = 1
for i in range(number,0,-1):
    fact*=i
    
print(fact)

# createame using while loop
number = 10
fact = 1
i = number
while i > 0:
    fact *= i
    i -= 1
print(fact)