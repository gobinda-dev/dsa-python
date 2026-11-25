arr = [4, 5, 6, 7, 0, 1, 2]
target = 1


def findMin(arr, target):
    low = 0
    high = len(arr) - 1
    ans = float("inf")

    while low <= high:
        mid = (low + high) // 2

        # Left half is sorted

        if arr[low] <= arr[mid]:
            ans = min(ans, arr[low])
            low = mid + 1
        elif arr[mid] <= arr[high]:
            ans = min(ans, arr[mid])
            high = mid - 1

    return ans


print(findMin(arr, 1))
