#14. Reverse a List

numbers = [1, 2, 3, 4, 5, 6]
reverse = []

for i in range(len(numbers) - 1, -1, -1):
    reverse.append(numbers[i])

print("Reversed list:", reverse)