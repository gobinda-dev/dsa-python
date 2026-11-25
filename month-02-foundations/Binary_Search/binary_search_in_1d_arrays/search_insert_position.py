# Implement Search Insert Position
arr = [1, 2, 4, 7]


def search_insert(arr, target):
    n = len(arr)
    low = 0
    high = n - 1
    ans = -1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] > target:
            high = mid - 1
        else:
            low = mid + 1

    if low > high:
        return mid
    return ans


print(search_insert(arr, 2))
