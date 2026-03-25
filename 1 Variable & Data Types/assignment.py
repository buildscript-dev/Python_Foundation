# Assignment Question


# 1. Stores your name, age, city, goal, and daily study hours in variables
name = "build"
age = 20
city = "bhilai"
goal = "Python Engineer"
study_hour = 10

# 2. Prints a paragraph about you using f-strings — something like: "My name is [name]. I am [age] years old from [city]. My goal is to become a [goal] by studying [hours] hours every day."
print(f"My name is {name} and I am {age} years old,")
print(f"My city is {city} and my goal is {goal},")
print(f"My study hour is {study_hour}.")

# 3. Includes at least one use of .title() or .upper()
print(f"My name is {name.title()}")
# 4. Prints the type of each variable using type()
print(type(name))
print(type(age))
print(type(city))
print(type(goal))
print(type(study_hour))

# 5. Has a math section that calculates and prints: how many total hours you will study in 90 days
total_hour = study_hour * 90
print(f"{total_hour} is the total hours i study in 90 days.")

# Then answer this question to yourself before you sleep:
# What will print(10 / 3) and print(10 // 3) output, and why are they different?
print(10 / 3) # Output - 3.3333333
print(10 // 3) # Output - 3 // Floor Division