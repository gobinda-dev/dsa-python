# insertion sorting
# arr = [3, 1, 2, 4, 6, 7, 9, 8, -10, 5]


# Ascending order
# TC : O(n*n)
# SC : O(1)
def insertion_sort(arr):
    n = len(arr)
    for i in range(n):
        j = i
        while j > 0 and arr[j - 1] > arr[j]:
            # swap
            arr[j - 1], arr[j] = arr[j], arr[j - 1]
            j -= 1
            # print(arr)

    return arr


# print(insertion_sort(arr))


def insertion_sort_desc(arr):
    n = len(arr)
    for i in range(n):
        j = i
        while j > 0 and arr[j] > arr[j - 1]:
            # Swap
            arr[j], arr[j - 1] = arr[j - 1], arr[j]
            j -= 1

    return arr


# print(insertion_sort_desc(arr))


# selection sort
# TC : O((n**2)
# SC : O(1)


arr = [24, 35, 23, 43, 56, 65, 33, 22, 27, -11, 0]
n = len(arr)


def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# print(selection_sort(arr))


def selection_sort_desc(arr):
    n = len(arr)
    for i in range(0, n - 1):
        max_index = i

        for j in range(i + 1, n):
            if arr[j] > arr[max_index]:
                max_index = j

        arr[i], arr[max_index] = arr[max_index], arr[i]

    return arr


# print(selection_sort_desc(arr))

# Bubble Sort
# TC : O(n*n)
# SC : O(1)


def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1, 0, -1):
        for j in range(0, i):
            if arr[j] > arr[j + 1]:
                # swap
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


# print(bubble_sort(arr))


def bubble_sort_desc(arr):
    n = len(arr)
    for i in range(n - 1, 0, -1):
        for j in range(0, i):
            if arr[j] < arr[j + 1]:
                # Swap
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# print(bubble_sort_desc(arr))

# arr = [3, 1, 2, 4, 6, 7, 5]
# n = len(arr)


# Merge Sort
# TC : O(nlogn)
# SC : O(n)


def merge_sort(arr, low, high):
    if low >= high:
        return
    mid = (low + high) // 2

    merge_sort(arr, low, mid)
    merge_sort(arr, mid + 1, high)
    merge(arr, low, mid, high)


def merge(arr, low, mid, high):
    temp = []
    left = low
    right = mid + 1

    while left <= mid and right <= high:
        if arr[left] <= arr[right]:
            temp.append(arr[left])
            left += 1
        else:
            temp.append(arr[right])
            right += 1

    while left <= mid:
        temp.append(arr[left])
        left += 1

    while right <= high:
        temp.append(arr[right])
        right += 1

    for i in range(low, high + 1):
        arr[i] = temp[i - low]


# merge_sort(arr, 0, n - 1)


# Quick Sort :
# TC : O(nlogn)
# SC : O(1)

arr = [3, 1, 2, 4, 6, 7, 5, 0, -34]
n = len(arr)


def quick_sort(arr, low, high):
    if low < high:
        partition = f_index(arr, low, high)

        quick_sort(arr, low, partition - 1)
        quick_sort(arr, partition + 1, high)

    return arr


def f_index(arr, low, high):
    pivot = arr[low]
    i = low
    j = high
    while i < j:
        while i <= high - 1 and arr[i] <= pivot:
            i += 1
        while j >= low + 1 and arr[j] > pivot:
            j -= 1

        if i < j:
            arr[i], arr[j] = arr[j], arr[i]

    arr[low], arr[j] = arr[j], arr[low]

    return j


print(quick_sort(arr, 0, n - 1))
