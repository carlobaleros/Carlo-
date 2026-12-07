# Create a list of 10 integers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Create a new list for even numbers
even_numbers = []

# Check each number
for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

# Display the original and filtered lists
print("Original List:", numbers)
print("Even Numbers:", even_numbers)