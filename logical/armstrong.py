number = 372
temp = number
sum = 0
while number!=0:
    rem = number%10
    sum+=(pow(rem,3))
    number=number//10

if sum==temp:
    print("armstrong")
else:
    print("Not armstrong")
    
    
# find all 3 digit armstrong numbers
for num in range(100, 1000):
    temp = num
    sum = 0
    while num!=0:
        rem = num%10
        sum+=(pow(rem,3))
        num=num//10
    if sum==temp:
        print(temp, end=" ")