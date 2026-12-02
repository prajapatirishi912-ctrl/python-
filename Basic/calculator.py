num1 =float(input("Enter a First number:"))
num2 =float(input("Enter a Second number:"))

print("\n Select a operation:")
print("1. ADD (+)")
print("2. SUB (-)")
print("3. MUTLI (*)")
print("4. DIV (+)")


choice =input("Enter your Choice:")

if  choice == "1":
    result = num1 + num2
    print(" ADD :", result)
elif  choice == "2":
    result = num1 - num2
    print(" ADD :", result)
elif  choice == "3":
    result = num1 * num2
    print(" ADD :", result)
elif  choice == "4":
    result = num1 / num2
    print(" ADD :", result)
else:
    print("Invalid choice!")




