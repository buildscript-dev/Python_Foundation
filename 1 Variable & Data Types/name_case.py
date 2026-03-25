
# Question Sets -

# 1. Personal Message: Store a person’s name in a variable, and print a mes-
# sage to that person. Your message should be simple, such as, “Hello Eric,
# would you like to learn some Python today?”

name = "Mark"
message = "Downloading in Done, Sir!!!"
print("Hello, " + name)
print(message)

# 2. Name Cases: Store a person’s name in a variable, and then print that per-
# son’s name in lowercase, uppercase, and titlecase.

anotherName = "anant Ambani"
print(anotherName.lower())
print(anotherName.upper())
print(anotherName.title())

# 3. Famous Quote: Find a quote from a famous person you admire. Print the
# quote and the name of its author. Your output should look something like the
# following, including the quotation marks:
# Albert Einstein once said, “A person who never made a
# mistake never tried anything new.”

quotes = "Stay hungry, stay foolish."
print("Steve Jobs once said, "+ "\""+quotes+"\"")

# 4. Famous Quote 2: Repeat Exercise 2-5, but this time store the famous per-
# son’s name in a variable called famous_person. Then compose your message
# and store it in a new variable called message. Print your message.

authorName = "Steve Jobs   ".strip()
authorName = authorName.capitalize() + " once said " + quotes
# print(authorName.title() + " once said, "+ "\""+quotes+"\"")
print(authorName)

# 2-7. Stripping Names: Store a person’s name, and include some whitespace
# characters at the beginning and end of the name. Make sure you use each
# character combination, "\t" and "\n", at least once.
# Print the name once, so the whitespace around the name is displayed.
# Then print the name using each of the three stripping functions, lstrip(),
# rstrip(), and strip()