# Part 2:
# Write a Python program to find the multiplication and division of two numbers.
# Ask the user to input two numbers (num1 and num2).
# Given those two numbers, multiply them together to find the output.
# Also, divide num1/num2 to find the output.

# instruct user to enter first number
# use end=' ' to keep input on same line as prompt
print("Enter the first number:", end=" ")
# initialize num1 variable to store user input as an integer
num1 = int(input())
# instruct user to enter second number
# use end=' ' to keep input on same line as prompt
print("Enter the second number:", end=" ")
# initialize num2 variable to store user input as an integer
num2 = int(input())

# Given those two numbers, multiply them together to find the output.
product = num1 * num2
# print the product of the two numbers
print("The product of the two numbers is:", product)

# Check if num2 is not zero to avoid division by zero error
if num2 != 0:
    # Also, divide num1/num2 to find the output.
    divide = num1 / num2
    # print the division of the two numbers
    print("The division of the two numbers is:", divide)
else:
    # print an error message if num2 is zero
    print("Cannot divide by zero.")
