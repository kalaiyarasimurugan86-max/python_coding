# Get the first number from the user
num1 = int(input("Enter First Number: "))

# Get the second number from the user
num2 = int(input("Enter Second Number: "))

# Get the third number from the user
num3 = int(input("Enter Third Number: "))

# Check whether the first number is the largest
if num1 >= num2 and num1 >= num3:
    largest = num1

# Check whether the second number is the largest
elif num2 >= num1 and num2 >= num3:
    largest = num2

# If neither first nor second is largest, third is largest
else:
    largest = num3

# Display the largest number
print("The largest number is", largest)
