#  add two numbers
def add_numbers(a, b):
    sum = a + b
    print("The sum is:", sum)

# subtract two numbers
def subtract_numbers(a, b):
    difference = a - b
    print("The difference is:", difference)

# Get input from the user and convert to integers
number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))


print("You entered:", number1, "and", number2)

add_numbers(number1, number2)
subtract_numbers(number1, number2)
