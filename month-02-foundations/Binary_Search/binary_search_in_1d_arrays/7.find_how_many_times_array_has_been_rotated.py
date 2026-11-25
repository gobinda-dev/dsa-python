# TC : O()


arr = [4, 5, 6, 7, 1, 2, 3]


def findIndex(arr):
    low = 0
    high = len(arr) - 1
    ans = float("inf")
    index = -1
    while low <= high:
        mid = (low + high) // 2

        if arr[low] <= arr[high]:
            if arr[low] < ans:
                ans = arr[low]
                index = low
                break
        elif arr[low] <= arr[mid]:
            if arr[low] < ans:
                ans = arr[low]
                index = low
            low = mid + 1
        else:
            high = mid - 1
            if ans[mid] < ans:
                ans = arr[mid]
                index = mid
    return index


print(findIndex(arr))
