#13. Print Specific Index Elements

numbers = [10, 20, 30, 40, 50]

for i in range(len(numbers)):
    if i == 1 or i == 3 or i == 4:
        print(numbers[i])