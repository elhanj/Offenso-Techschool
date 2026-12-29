#1\. Count Occurrences

numbers = [10, 20, 10, 30, 10, 40]
count = 0
for num in numbers:
    if num == 10:
        count += 1
print("Number of occurrences of 10:", count)