# Date : 08/07/2026
# Selection Sort
"""Select the current index and find the minimum element in the array"""

arr_num = [34, 44, 11, 77,45,56]
len_ = len(arr_num)


def selection_sort(arr, n):
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        # swap
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr


# print(selection_sort(arr_num, len_))


def bubble_sort(arr, n):
    for i in range(n - 1, 0, -1):
        for j in range(0, i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# print(bubble_sort(arr_num, len_))


def insertion_sort(arr, n):
    for i in range(n):
        j = i
        while j > 0 and arr[j - 1] > arr[j]:
            # swap
            arr[j - 1], arr[j] = arr[j], arr[j - 1]
            j -= 1
            print(arr)
    return arr


print(insertion_sort(arr_num, len_))
