#2. Print Even Position Elements

numbers = [1, 2, 3, 4, 5, 6]
pos = 1

for num in numbers:
    if pos % 2 == 0:
        print(num)
    pos += 1