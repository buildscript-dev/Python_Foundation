age = 20
# message = "Happy " + age + "rd Birthday."
# print(message)

# This Return an Error - TypeError
# Here, Can't convert 'int age' object ot str implicitly


# To Fix this you need to use str() Function
message = "Happy " + str(age) + "rd Birthday."
print(message)


# Question Set -
# 1. Number Eight: Write addition, subtraction, multiplication, and division
# operations that each result in the number 8. Be sure to enclose your operations
# in print statements to see the results. You should create four lines that look
# like this:
print(5 + 3)
print(9 - 1)
print(4 * 2)
print(16 / 2)

# Your output should simply be four lines with the number 8 appearing once
# on each line.


# 2. Favorite Number: Store your favorite number in a variable. Then, using
# that variable, create a message that reveals your favorite number. Print that
# message.
favNumber = 69
supriseMsg = "Number "+ str(favNumber)  +", You won the Game!!!"
print(supriseMsg)