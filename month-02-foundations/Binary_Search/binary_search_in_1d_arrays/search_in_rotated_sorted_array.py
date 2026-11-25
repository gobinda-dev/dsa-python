arr = [7, 8, 9, 1, 2, 3, 4, 5, 6]


def searchRotated_arr(arr, target):
    n = len(arr)
    low = 0
    high = n - 1

    while low <= high:
        mid = (low + high) // 2
        if target == arr[mid]:
            return mid

        if arr[mid] <= arr[high]:
            # right sorted
            if arr[mid] <= target and target <= arr[high]:
                low = mid + 1
            else:
                high = mid - 1

        else:
            # left sorted
            if arr[low] <= target and target <= arr[mid]:
                high = mid - 1
            else:
                low = mid + 1

    return -1


print(searchRotated_arr(arr, 10))
