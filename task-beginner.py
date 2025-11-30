#Variables
#1

pi = 22/7
print(type(pi))

#2

#for = 4
#The code can't be initiated or you can't assign any value to the 'for' variable as it is a keyword in Python language.

#3

# Define the variables
principal = 10000  # Principal amount in currency units
rate_of_interest = 5  # Annual interest rate in percent
time = 3  # Time in years

# Calculate Simple Interest
simple_interest = (principal * rate_of_interest * time) / 100

# Display the result
print("Simple Interest for 3 years is:", simple_interest)

#Numbers
#1

def format_number(value, fmt):
    formatted = format(value, fmt)
    return formatted

# Call the function with 145 and 'o'
result = format_number(356, 'o')
print("Formatted result:", result)

#2

# Define the radius of the pond in meters
radius = 84

# Define the value of π (pi)
pi = 3.14

# Calculate the area of the pond using the formula: Area = π × r²
pond_area = pi * (radius ** 2)

# Define the amount of water per square meter in liters
water_per_sq_meter = 1.4

# Calculate the total amount of water in the pond
total_water = pond_area * water_per_sq_meter

# Convert the total water to an integer to remove decimal points
total_water_int = int(total_water)

# Print the result
print("The Area of the pond is (sqr.meters):", pond_area)
print("Total amount of water in the pond (liters):", total_water_int)

#3

# Define the distance in meters
distance = 490

# Define the time in minutes and convert to seconds
time_minutes = 7
time_seconds = time_minutes * 60  # 7 minutes = 420 seconds

# Calculate speed using the formula: Speed = Distance / Time
speed_mps = distance / time_seconds

# Convert to integer to remove decimal point
speed_mps_int = int(speed_mps)

# Print the result
print("Speed in meters per second:", speed_mps_int)

#List
#1

#Defined list
justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]

#Calculate the number of members in the Justice League
print("Total members:", len(justice_league))

#Batman recruited Batgirl and Nightwing as new members.Add them to your list.
justice_league.append("Batgirl")
justice_league.append("Nightwing")
print(justice_league)

#Wonder Woman is now the leader of the Justice League.Move her to the beginning of the list.
justice_league.pop(2)
justice_league.insert(0, "Wonder Woman")
print(justice_league)

#Aquaman and Flash are having conflicts, and you need to separate them. Choose either "Green Lantern" or "Superman"and move them in between Aquaman and Flash
justice_league.pop(5)
justice_league.insert(4, "Green Lantern")
print(justice_league)

#The Justice League faced a crisis, and Superman decided to assemble a new team. Replace the existing list with the followingnew members: "Cyborg".....
#Wonder Woman is no longer the leader as well as shes kicked out
justice_league1 = ['Superman','Wonder Woman','Batman', 'Flash', 'Green Lantern', 'Aquaman', 'Batgirl', 'Nightwing']
print(justice_league1)
justice_league1.pop(1)
justice_league1.pop(1)
justice_league1.pop(1)
justice_league1.pop(1)
justice_league1.pop(1)
justice_league1.pop(1)
justice_league1.pop(1)
print(justice_league1)

#Now lets add new team!
justice_league1.append("Cyborg")
justice_league1.append("Shazam")
justice_league1.append("Hawkgirl")
justice_league1.append("Martian Manhunter")
justice_league1.append("Green Arrow")
print(justice_league1)

#If Condition
#1 


