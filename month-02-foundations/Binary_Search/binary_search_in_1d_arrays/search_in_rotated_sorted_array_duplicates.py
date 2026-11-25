arr = [7, 8, 1, 2, 3, 3, 4, 5, 6]
arr1 = [3, 3, 1, 2, 3, 3, 3, 3]
arr2 = [6, 6, 1, 2, 3, 3, 4, 4, 5]
target = 10


def searchRotated(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return True
        if arr[low] == arr[mid] == arr[high]:
            low += 1
            high -= 1
            continue
        if arr[low] <= arr[mid]:
            if arr[low] <= target and arr[mid] > target:
                high = mid - 1
            else:
                low = mid + 1

        elif arr[mid] <= arr[high]:
            if arr[mid] < target and arr[high] >= target:
                low = mid + 1
            else:
                high = mid - 1
    return False


print(searchRotated(arr2, target))
