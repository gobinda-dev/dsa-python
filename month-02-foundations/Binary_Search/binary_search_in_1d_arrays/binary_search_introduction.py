arr = [2, 4, 6, 7, 9, 12, 16, 18]


def binary_search(arr, target):
    n = len(arr)

    low = 0
    high = n - 1
    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            # Target found
            return mid
        elif arr[mid] < target:
            # Search target on the right part of the array.
            low = mid + 1
        else:
            # Search target on the left part of the array
            high = mid - 1
    return -1


# print(binary_search(arr, 18))


def recursive_binary_search(arr, low, high, target):
    if low > high:
        return -1
    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return recursive_binary_search(arr, mid + 1, high, target)
    else:
        return recursive_binary_search(arr, low, mid - 1, target)


def search(arr, target):
    return recursive_binary_search(arr, 0, len(arr) - 1, 13)


print(search(arr, 13))
