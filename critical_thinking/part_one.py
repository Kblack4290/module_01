# Part 1:
# Write a Python program to find the addition and subtraction of two numbers.
# Ask the user to input two numbers (num1 and num2).
# Given those two numbers, add them together to find the output.
# Also, subtract the two numbers to find the output.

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

# Given those two numbers, add them together to find the output.
sum = num1 + num2
# print the sum of the two numbers
print("The sum of the two numbers is:", sum)
# Also, subtract the two numbers to find the output.
difference = num1 - num2
# print the difference of the two numbers
print("The difference of the two numbers is:", difference)
