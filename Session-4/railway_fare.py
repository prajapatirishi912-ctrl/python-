
# # Railway Fare Calculator
# Q-1
# distance = float(input("Enter journey distance in km: "))
# travel_class = input("Enter travel class (SL, 3A, 2A): ")

# # Calculate fare
# if travel_class == "SL":
#     fare = distance * 0.80
#     print("Travel Class: Sleeper (SL)")
#     print("Fare: ₹" + str(fare))

# elif travel_class == "3A":
#     fare = distance * 2.10
#     print("Travel Class: AC 3 Tier (3A)")
#     print("Fare: ₹" + str(fare))

# elif travel_class == "2A":
#     fare = distance * 3.00
#     print("Travel Class: AC 2 Tier (2A)")
#     print("Fare: ₹" + str(fare))

# else:
#     print("Error: Invalid travel class!")
#     print("Please enter SL, 3A or 2A.")



# Q-2

# Railway Fare Calculator

# Get passenger details
# distance = float(input("Enter journey distance in km: "))
# travel_class = input("Enter travel class (SL, 3A, 2A): ")
# age = int(input("Enter passenger age: "))

# # Calculate fare
# if travel_class == "SL":

#     base_fare = distance * 0.80

#     # Age-based concession
#     if age >= 60:
#         concession = base_fare * 40 / 100

#     elif age < 12:
#         concession = base_fare * 50 / 100

#     else:
#         concession = 0

#     final_fare = base_fare - concession

# elif travel_class == "3A":

#     base_fare = distance * 2.10
#     concession = 0
#     final_fare = base_fare

# elif travel_class == "2A":

#     base_fare = distance * 3.00
#     concession = 0
#     final_fare = base_fare

# else:
#     print("Invalid travel class!")
#     exit()

# # Print fare details
# print("\n====== RAILWAY FARE DETAILS ======")
# print("Travel Class:", travel_class)
# print("Passenger Age:", age)
# print("Base Fare: ₹" + str(base_fare))
# print("Concession: ₹" + str(concession))
# print("Final Fare: ₹" + str(final_fare))
# print("==================================")

# Q-3

# Railway Fare Calculator

# # Get passenger details
# distance = float(input("Enter journey distance in km: "))
# travel_class = input("Enter travel class (SL, 3A, 2A): ")
# age = int(input("Enter passenger age: "))

# # Validate distance and age
# if distance <= 0:
#     print("Error: Distance must be greater than 0 km.")

# elif distance > 3000:
#     print("Error: Distance cannot exceed 3000 km.")

# elif age < 1 or age > 120:
#     print("Error: Age must be between 1 and 120.")

# # Calculate fare
# elif travel_class == "SL":

#     base_fare = distance * 0.80

#     # Age-based concession
#     if age >= 60:
#         concession = base_fare * 40 / 100

#     elif age < 12:
#         concession = base_fare * 50 / 100

#     else:
#         concession = 0

#     final_fare = base_fare - concession

#     print("\n====== RAILWAY FARE ======")
#     print("Base Fare: ₹" + str(base_fare))
#     print("Concession: ₹" + str(concession))
#     print("Final Fare: ₹" + str(final_fare))

# elif travel_class == "3A":

#     base_fare = distance * 2.10
#     concession = 0
#     final_fare = base_fare

#     print("\n====== RAILWAY FARE ======")
#     print("Base Fare: ₹" + str(base_fare))
#     print("Concession: ₹" + str(concession))
#     print("Final Fare: ₹" + str(final_fare))

# elif travel_class == "2A":

#     base_fare = distance * 3.00
#     concession = 0
#     final_fare = base_fare

#     print("\n====== RAILWAY FARE ======")
#     print("Base Fare: ₹" + str(base_fare))
#     print("Concession: ₹" + str(concession))
#     print("Final Fare: ₹" + str(final_fare))

# else:
#     print("Error: Invalid travel class!")
#     print("Please enter SL, 3A or 2A.")

# Q-4

# Railway Fare Calculator

# # Get passenger details
# travel_class = input("Enter travel class (SL, 3A, 2A): ")
# distance = float(input("Enter journey distance in km: "))
# age = int(input("Enter passenger age: "))

# # Validate inputs
# if distance <= 0:
#     print("Error: Distance must be greater than 0 km.")

# elif distance > 3000:
#     print("Error: Distance cannot exceed 3000 km.")

# elif age < 1 or age > 120:
#     print("Error: Age must be between 1 and 120.")

# # Calculate Sleeper fare
# elif travel_class == "SL":

#     base_fare = distance * 0.80

#     if age >= 60:
#         concession = base_fare * 40 / 100

#     elif age < 12:
#         concession = base_fare * 50 / 100

#     else:
#         concession = 0

#     final_fare = base_fare - concession

#     print("\n================================")
#     print("       RAILWAY TICKET")
#     print("================================")
#     print("Class:\t\t" + travel_class)
#     print("Distance:\t" + str(distance) + " km")
#     print("Age:\t\t" + str(age))
#     print("--------------------------------")
#     print("Base Fare:\t₹" + str(base_fare))
#     print("Concession:\t₹" + str(concession))
#     print("Final Fare:\t₹" + str(final_fare))
#     print("================================")
#     print("       Thank You!")
#     print("================================")

# # Calculate AC 3 Tier fare
# elif travel_class == "3A":

#     base_fare = distance * 2.10
#     concession = 0
#     final_fare = base_fare

#     print("\n================================")
#     print("       RAILWAY TICKET")
#     print("================================")
#     print("Class:\t\t" + travel_class)
#     print("Distance:\t" + str(distance) + " km")
#     print("Age:\t\t" + str(age))
#     print("--------------------------------")
#     print("Base Fare:\t₹" + str(base_fare))
#     print("Concession:\t₹" + str(concession))
#     print("Final Fare:\t₹" + str(final_fare))
#     print("================================")
#     print("       Thank You!")
#     print("================================")

# # Calculate AC 2 Tier fare
# elif travel_class == "2A":

#     base_fare = distance * 3.00
#     concession = 0
#     final_fare = base_fare

#     print("\n================================")
#     print("       RAILWAY TICKET")
#     print("================================")
#     print("Class:\t\t" + travel_class)
#     print("Distance:\t" + str(distance) + " km")
#     print("Age:\t\t" + str(age))
#     print("--------------------------------")
#     print("Base Fare:\t₹" + str(base_fare))
#     print("Concession:\t₹" + str(concession))
#     print("Final Fare:\t₹" + str(final_fare))
#     print("================================")
#     print("       Thank You!")
#     print("================================")

# else:
#     print("Error: Invalid travel class!")
#     print("Please enter SL, 3A or 2A.")

