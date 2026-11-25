arr = [10, 20, 25, 25, 30, 40, 50]


def floor_ceil(arr, x):
    n = len(arr)
    low = 0
    high = n - 1
    floor = -1
    ceil = -1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] >= x:
            ceil = mid
            high = mid - 1
        else:
            low = mid + 1

    low = 0
    high = ceil
    while low <= high:
        mid = (low + high) // 2

        if arr[mid] <= x:
            floor = mid
            low = mid + 1
        else:
            high = mid - 1

    return floor, ceil


print(floor_ceil(arr, 26))


def floor_ceil_clean(arr, x):
    n = len(arr)
    low = 0
    high = n - 1
    floor = -1
    ceil = -1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == x:
            floor = mid
            ceil = mid

        elif arr[mid] < x:
            floor = mid
            low = mid + 1
        else:
            ceil = mid
            high = mid - 1
    return floor, ceil


print(floor_ceil_clean(arr, 60))
