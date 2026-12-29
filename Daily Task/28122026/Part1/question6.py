#6. Remove Duplicates

numbers = [1, 2, 2, 3, 3, 3, 4]
unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print("List without duplicates:", unique_numbers)