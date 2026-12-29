#3. Elements Greater Than Average

num = [5, 10, 15, 20, 25]
total = 0

for n in num:
    total += n

average = total / len(num)

for num in num:
    if num > average:
        print(num)