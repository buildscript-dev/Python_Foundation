# What is Interpreter?
# Interpertre is a program....
# That reads and executes the code line by line...

# Syntax Highlighting
"""
Purple -> Keywords
Green -> Strings
Blue -> Numbers
Red -> Errors
"""
from traceback import print_tb

print("Hello, Build!") # String
print(456) # Number
# print("Hello) # Error


# Variable -

message = "Hello, Build Script!"
print(message)

message = "Hello Build Script Crash Course!"
print(message)

""" We can see that change the value of a variable in code at any time
and Python willl always keep track of its current value"""

_Age1 = 213 # Contains Number, letter and _ .
# 1_Age = "234" # But can not start from Numbers.

# Check NameError.py

# Data Types

# String
reply = "Yes..." # Sequence of Characters.
print("Are you a Gay? " + reply)

# Changing Case in a String with Methods
# name.py

# Combining or Concatenating Strings
first_name = "build"
last_name = "Script"
full_name = first_name + " " + last_name # (+) Symbol is to combine strings
print(full_name) # This Process is known as Concatenation.
print("Hello, " + full_name.title() + "!")

# Adding Whitespace to String with Tabs or Newlines
print("I love\tPython!") # Adding tab using \t
print("I love\nPython!") # Newline using \n
print("\n\tI\n\tLove\n\tPython!") # Combining Both \n and \t


# Stripping Whitespace
# We can use rstrip() method...
noWhiteSpace = "I\'m Build Script\'s AI!!!    "
print(noWhiteSpace.rstrip())

noWhiteSpace = "I\'m Build Script\'s AI!!!    "
noWhiteSpace = noWhiteSpace.rstrip()

print(noWhiteSpace)