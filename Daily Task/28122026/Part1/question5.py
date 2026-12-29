#5. Find the Second Largest Number

numbers = [10, 20, 30, 40, 50]

largest = numbers[0]
second_largest = numbers[0]

for i in numbers:
    if i > largest:
        second_largest = largest
        largest = i
    elif i > second_largest and i != largest:
        second_largest = i

print("Second largest number:", second_largest)