

fee = 1200
rate = 5.5
gym_name = "Fitness Club"
is_open = True
workouts = ["Running", "Yoga", "Cycling"]

trainer = {
    "name": "Rahul",
    "age": 28
}


print("Fee:", type(fee))
print("Rate:", type(rate))
print("Gym Name:", type(gym_name))
print("Open:", type(is_open))
print("Workouts:", type(workouts))
print("Trainer:", type(trainer))


fee_copy = fee

print("\nBefore changing fee_copy:")
print("ID of fee:", id(fee))
print("ID of fee_copy:", id(fee_copy))

# Change fee_copy

fee_copy = 2000

print("\nAfter changing fee_copy:")
print("Fee:", fee)
print("Fee Copy:", fee_copy)
print("ID of fee:", id(fee))
print("ID of fee_copy:", id(fee_copy))
