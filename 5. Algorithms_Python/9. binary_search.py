numbers = [2, 5, 8, 12, 16, 20]

target = 16

left = 0
right = len(numbers) - 1

while left <= right:
    mid = (left + right) // 2

    if numbers[mid] == target:
        print(f"Found at index {mid}")
        break

    elif numbers[mid] < target:
        left = mid +1

    else:
        right = mid -1

    
# Linear Search: O(n)
# Binary Search: O(log n)