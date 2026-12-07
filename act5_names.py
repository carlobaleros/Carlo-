# Ask the user to enter 5 names
names = []

for i in range(5):
    name = input("Enter a name: ")
    names.append(name)

# Display names in reverse order using slicing
print("\nNames in Reverse Order:", names[::-1])

# Display names in alphabetical order
print("Names in Alphabetical Order:", sorted(names))

# Display the original list
print("Original List:", names)