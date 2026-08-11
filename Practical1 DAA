#Bubble sort
def bubble_sort(arr):
    n = len(arr)

    for i in range(n - 1):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr



arr = list(map(int, input("Enter elements: ").split()))

print("Original array:", arr)
print("Sorted array:", bubble_sort(arr))


#Selection sort
def selection_sort(arr):
    n = len(arr)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


arr = list(map(int, input("Enter elements: ").split()))

print("Original array:", arr)
print("Sorted array:", selection_sort(arr))

#Insertion sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr



arr = list(map(int, input("Enter elements: ").split()))

print("Original array:", arr)
print("Sorted array:", insertion_sort(arr))


#Merge sort
def merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Main program
arr = list(map(int, input("Enter elements: ").split()))

print("Original array:", arr)
print("Sorted array:", merge_sort(arr))


#Quick sort
def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    pivot = arr[0]

    left = []
    right = []

    for x in arr[1:]:
        if x <= pivot:
            left.append(x)
        else:
            right.append(x)

    return quick_sort(left) + [pivot] + quick_sort(right)


# Main program
arr = list(map(int, input("Enter elements: ").split()))

print("Original array:", arr)
print("Sorted array:", quick_sort(arr))
