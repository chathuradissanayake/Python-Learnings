# Bubble Sort Idea (Very Important Concept)

numbers = [5, 2, 9, 1, 8, 2, 5]

n = len(numbers)

for i in range(n):
    for j in range (n-i-1):  #largest element already moves to the end
        if numbers[j] > numbers[j+1]:
            numbers[j], numbers[j+1] = numbers[j+1], numbers[j]

print(numbers)


# temp = numbers[j]
# numbers[j] = numbers[j + 1]
# numbers[j + 1] = temp



# Think like this:

# Compare adjacent elements
# Swap if they are in wrong order
# Repeat until sorted

# Best case (already sorted)	O(n)
# Worst case	O(n²)