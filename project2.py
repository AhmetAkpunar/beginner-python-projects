
# ✅ Project 2: Age Check
# Practice input, type conversion, and conditions.

# Ask the user for their age.
# If under 18 → print “You are not an adult”.
# Else → print “You are an adult”.
# Ask for birth year and calculate age (use 2025).

birth_year = int(input("Enter your birth year: "))
your_age = 2025-birth_year

if your_age < 18: print("Unfortunately you are not an adult :(( ")
else:print("You are an adult!")