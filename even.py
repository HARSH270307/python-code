# Take input from user (list of numbers)
numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

# Filter even numbers
even_numbers = [num for num in numbers if num % 2 == 0]

# Print result
print("Even numbers:", even_numbers)
