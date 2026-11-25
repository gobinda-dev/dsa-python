arr = [2, 4, 6, 8, 8, 8, 11, 13]


def searchRange(arr, target):
    n = len(arr)
    low = 0
    high = n - 1
    first = -1
    last = -1
    # perform lower bound such that arr[i] ==target with minimum index
    while low <= high:
        mid = (low + high) // 2

        if arr[mid] >= target:
            if arr[mid] == target:
                first = mid
            high = mid - 1

        else:
            low = mid + 1
    low = 0
    high = n - 1

    # Searching for the last occurrence of the target.
    while low <= high:
        mid = (low + high) // 2

        if arr[mid] <= target:
            if arr[mid] == target:
                last = mid
            low = mid + 1
        else:
            high = mid - 1

    return [first, last]


print(searchRange(arr, 11))
