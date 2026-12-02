# Q-1

# College Fest Gate Visitor Counter

# count = 0

# name = input("Enter visitor name (or type 'done' to finish): ")

# while name != "done":
#     count = count + 1

#     name = input("Enter visitor name (or type 'done' to finish): ")

# print("\nTotal visitors entered: " + str(count))

# Q-2
# College Fest Gate Visitor Counter

# Volunteer Code Check

# secret_code = "FEST26"
# attempts = 0
# unlocked = False

# while attempts < 3 and unlocked == False:
#     code = input("Enter volunteer code: ")
#     attempts = attempts + 1

#     if code == secret_code:
#         unlocked = True

# if unlocked == True:
#     print("Gate unlocked")

#     # Visitor Counter
#     count = 0

#     name = input("Enter visitor name (or type 'done' to finish): ")

#     while name != "done":
#         count = count + 1
#         name = input("Enter visitor name (or type 'done' to finish): ")

#     print("\nTotal visitors entered: " + str(count))

# else:
#     print("Locked after 3 wrong attempts")

# Q-3
# Fixed Token Counter

# tokens = 5

# while tokens > 0:
#     print("Token left:", tokens)
#     tokens = tokens - 1

# print("All tokens used!")

# Q-4
# College Fest Star Banner

rows = int(input("Enter number of rows (1 to 8): "))

if rows >= 1 and rows <= 8:

    print("\nRight-Angled Star Triangle")

    i = 1
    while i <= rows:
        j = 1

        while j <= i:
            print("*", end="")
            j = j + 1

        print()
        i = i + 1

    print("\nInverted Star Triangle")

    i = rows
    while i >= 1:
        j = 1

        while j <= i:
            print("*", end="")
            j = j + 1

        print()
        i = i - 1

else:
    print("Please enter a number between 1 and 8.")
