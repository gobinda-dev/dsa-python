# TC : O(log(base 2)n)
# SC : O(1)

arr = [1, 2, 3, 7, 5, 6, 7, 8, 5, 1]


def findPeak(arr):
    n = len(arr)

    if n == 1 or arr[0] > arr[1]:
        return 0
    if arr[n - 1] > arr[n - 2]:
        return n - 1

    low = 1
    high = n - 2

    while low <= high:
        mid = (low + high) // 2

        if (arr[mid - 1] < arr[mid]) and (arr[mid] > arr[mid + 1]):
            return mid

        # Ascending
        elif arr[mid] > arr[mid - 1]:
            low = mid + 1

        # Descending
        elif arr[mid] > arr[mid + 1]:
            high = mid - 1

        # # On the valley
        else:
            low = mid + 1
    return -1


print(findPeak(arr))
