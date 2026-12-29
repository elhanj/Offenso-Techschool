#15. Find the Smallest Element and Its Index

numbers = [5, 4, 20, 8, 3, 15]

smallest = numbers[0]
index = 0

for i in range(len(numbers)):
    if numbers[i] < smallest:
        smallest = numbers[i]
        index = i

print("Smallest element:", smallest)
print("Index:", index)


