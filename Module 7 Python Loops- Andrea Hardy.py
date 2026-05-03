# Creating a list of 15 numbers
numbers = [10, 21, 32, 45, 50, 67, 78, 83, 91, 102, 115, 120, 137, 144, 159]

# Looping through the list
for number in numbers:
    # Checking if the number is even or odd
    if number % 2 == 0:
        print(str(number) + " is even")
    else:
        print(str(number) + " is odd")
