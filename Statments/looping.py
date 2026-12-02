# for , while

# for i in range(20):
    # print(i)

# for i in range(5,20):
# #     print(i)

# for i in range(1,10,2):
#     print(i)


# for i in range(1,10,-2):
#     print(i)


# i = 10
# while i<20:
#      print(i)



k = 1

a = int(input("Enter number: "))
b = int(input("Enter number: "))

c = input("Enter choice [*, -, +, /]: ")

match c:
    case '+':
        print(f"Add is: {a + b}")

    case '-':
        print(f"Sub is: {a - b}")

    case '*':
        print(f"Multiply is: {a * b}")

    case '/':
            print(f"Division is: {a / b}")

    case _:
        print("Invalid choice")
