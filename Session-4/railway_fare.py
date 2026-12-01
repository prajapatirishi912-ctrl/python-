
# Railway Fare Calculator

# Get journey details
distance = float(input("Enter journey distance in km: "))
travel_class = input("Enter travel class (SL, 3A, 2A): ")

# Calculate fare using if-elif-else
if travel_class == "SL":
    fare = distance * 0.80
    print("Travel Class: Sleeper (SL)")
    print("Total Fare: ₹" + str(fare))

elif travel_class == "3A":
    fare = distance * 2.10
    print("Travel Class: AC 3 Tier (3A)")
    print("Total Fare: ₹" + str(fare))

elif travel_class == "2A":
    fare = distance * 3.00
    print("Travel Class: AC 2 Tier (2A)")
    print("Total Fare: ₹" + str(fare))

else:
    print("Error: Invalid travel class!")
    print("Please enter SL, 3A or 2A.")
