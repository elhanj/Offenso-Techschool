#12. Replace Elements
#Replace every element with its double using range().

numbers = [22, 34, 56, 78, 98]
for i in range(len(numbers)):
    numbers[i] = numbers[i] * 2
print("Updated list:", numbers)