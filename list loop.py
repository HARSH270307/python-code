# Create a list of numbers from 1 to 20
numbers = []

for i in range(1, 21):
    numbers.append(i)

print("Numbers from 1 to 20:", numbers)

# Print numbers divisible by 5
print("Numbers divisible by 5:")
for num in numbers:
    if num % 5 == 0:
        print(num)
