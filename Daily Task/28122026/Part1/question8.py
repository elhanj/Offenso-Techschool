#8. Separate Positive and Negative Numbers

numbers = [5, -2, 8, -4, 10, -1]
positive = []
negative = []

for num in numbers:
    if num > 0:
        positive.append(num)
    elif num < 0:
        negative.append(num)

print("Positive numbers:", positive)
print("Negative numbers:", negative)