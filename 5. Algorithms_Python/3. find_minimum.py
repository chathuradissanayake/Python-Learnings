#Find Minimum Number

numbers = [5, 2, 9, 4, 7]
minimum = numbers[0]

for num in numbers:
    if num < minimum:
        minimum = num

print(minimum)