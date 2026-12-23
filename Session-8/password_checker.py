# password = input("Enter password: ")

# # Task 1
# print("Length:", len(password))
# print("First character:", password[0])
# print("Last character:", password[-1])
# print("Reverse password:", password[::-1])

# # Task 2
# digit = 0
# upper = 0
# lower = 0
# special = 0

# for ch in password:
#     if ch.isdigit():
#         digit = digit + 1
#     elif ch.isupper():
#         upper = upper + 1
#     elif ch.islower():
#         lower = lower + 1
#     else:
#         special = special + 1

# print("Digits:", digit)
# print("Uppercase:", upper)
# print("Lowercase:", lower)
# print("Special characters:", special)

# # Task 3
# if len(password) >= 8 and digit >= 1 and upper >= 1 and lower >= 1 and special >= 1:
#     print("Strength: Strong")
# elif len(password) >= 6 and digit >= 1 and (upper >= 1 or lower >= 1):
#     print("Strength: Medium")
# else:
#     print("Strength: Weak")

# # Task 4
# masked = password[:2] + "*" * (len(password) - 4) + password[-2:]

# print("Masked password:", masked)