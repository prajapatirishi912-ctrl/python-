# Q-1
# College Canteen Menu

# dishes = [
#     "Veg Sandwich",
#     "Masala Dosa",
#     "Paneer Pizza",
#     "Veg Burger",
#     "Pav Bhaji",
#     "Manchurian",
#     "French Fries",
#     "Cold Coffee"
# ]

# count = 0

# for dish in dishes:
#     count = count + 1
#     print(str(count) + ". " + dish)


# Q-2
# College Canteen Menu

# dishes = [
#     "Veg Sandwich",
#     "Masala Dosa",
#     "Paneer Pizza",
#     "Veg Burger",
#     "Pav Bhaji",
#     "Manchurian",
#     "French Fries",
#     "Cold Coffee"
# ]

# prices = [50, 80, 110, 70, 90, 65, 40, 35]

# # Print menu
# count = 0

# for dish in dishes:
#     count = count + 1
#     print(str(count) + ". " + dish)

# # Calculate total and costly dishes
# total = 0
# costly_count = 0

# for price in prices:
#     total = total + price

#     if price > 60:
#         costly_count = costly_count + 1

# print("\nTotal price of all dishes: ₹" + str(total))
# print("Number of dishes costing more than ₹60: " + str(costly_count))

# Q-3
# # Weekly Offer Slip

# print("\nWeekly Offer Slip")

# discount = 10

# for day in range(1, 7):
#     print("Day " + str(day) + ": ₹" + str(discount) + " off")
#     discount = discount + 5

# Q-4
# Canteen Board Name
board_name = "Sunshine College Canteen"

vowel_count = 0
space_count = 0

for letter in board_name:
    if letter in "aeiouAEIOU":
        vowel_count = vowel_count + 1

    if letter == " ":
        space_count = space_count + 1

print("\nCanteen Board Name: " + board_name)
print("Total vowels: " + str(vowel_count))
print("Total spaces: " + str(space_count))