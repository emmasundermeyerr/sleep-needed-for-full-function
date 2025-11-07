# Estimate sleep hours needed based on age
age = int(input("Enter your age: "))

# Formula: younger people need more sleep
sleep_needed = 9 - (age * 0.05)

# Make sure it doesn't go below 6 hours
if sleep_needed < 6:
    sleep_needed = 6

# Show result
print("You should get about", round(sleep_needed, 1), "hours of sleep.")
print("Data type of sleep_needed:", type(sleep_needed))
