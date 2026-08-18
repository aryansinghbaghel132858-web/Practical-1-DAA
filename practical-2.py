import time

def linear_search(arr, target):
    for index, element in enumerate(arr):
        if element == target:
            return index
    return -1

# Example usage and time analysis
arr = list(range(1, 100001))  # Large list for testing
target = 99999

start_time = time.time()
result = linear_search(arr, target)
end_time = time.time()

print(f"Linear Search Result: Index {result}")
print(f"Time taken for linear search: {end_time - start_time:.6f} seconds")


def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

# Example usage and time analysis
start_time = time.time()
result = binary_search(arr, target)
end_time = time.time()

print(f"Binary Search Result: Index {result}")
print(f"Time taken for binary search: {end_time - start_time:.6f} seconds")
