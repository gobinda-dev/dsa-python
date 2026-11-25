import math

arr = [3, 6, 7, 11]
h = 8

# TC : O(max(arr)*h)
# SC : O(1)


def findtime(arr, i):
    total_hrs = 0

    for j in range(len(arr)):
        total_hrs += math.ceil(arr[j] / i)
    return total_hrs


def find_banana_rate(arr, h):
    for i in range(1, max(arr) + 1):
        req_time = findtime(arr, i)

        if req_time <= h and req_time != -1:
            return i


# print(find_banana_rate(arr, h))


# Optimal Solution (Binary Search)
# TC : O(n*log(2)max(arr))

nums = [3, 6, 7, 11]
h = 7


def find(arr, h):
    low = 1
    high = max(arr)

    ans = high
    while low <= high:
        mid = (low + high) // 2

        req_time = findtime(arr, mid)
        if req_time <= h:
            ans = min(ans, mid)
            high = mid - 1
        else:
            low = mid + 1
    return ans


print(find(arr, h))
