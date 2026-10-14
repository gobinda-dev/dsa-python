arr = [40, 25, 19, 12, 9, 6, 2]

# Brute Solution
# TC : O(n*n)
# SC : O(1)


def reverse_pairs_brute(arr):
    n = len(arr)
    cnt = 0
    for i in range(n - 1):
        for j in range(i + 1, n):
            if arr[i] > 2 * arr[j]:
                cnt += 1

    return cnt


# print(reverse_pairs_brute(arr))


# Optimal SOlution


"""
# Time Complexity: O(n log n)
# countPairs(): O(n) per recursion level
# merge(): O(n) per recursion level
# Number of recursion levels: O(log n)

# Auxiliary Space Complexity: O(n)
# Temporary merge array: O(n)
# Recursion stack: O(log n)
# Returned integer: O(1)
# """


# TC : O(logn(n+n)) -> O(2nlogn)
# SC : O(n)


arr = [40, 25, 19, 12, 9, 6, 2]


def mergesort(arr, low, high):
    cnt = 0
    if low >= high:
        return cnt
    mid = (low + high) // 2

    cnt += mergesort(arr, low, mid)
    cnt += mergesort(arr, mid + 1, high)
    cnt += countPairs(arr, low, mid, high)
    merge(arr, low, mid, high)

    return cnt


def countPairs(arr, low, mid, high):
    cnt = 0
    right = mid + 1
    for i in range(low, mid + 1):
        while right <= high and arr[i] > 2 * arr[right]:
            right += 1
        cnt += right - (mid + 1)
    return cnt


def merge(arr, low, mid, high):
    n = len(arr)
    left = low
    right = mid + 1
    temp = []
    while left <= mid and right <= high:
        if arr[left] < arr[right]:
            temp.append(arr[left])
            left += 1
        else:
            temp.append(arr[right])
            right += 1
    while left <= mid:
        temp.append(arr[left])
        left += 1
    while right <= high:
        temp.append(arr[right])
        right += 1

    for i in range(low, high + 1):
        arr[i] = temp[i - low]


def reverse_pairs_optimal(arr):
    cnt = 0
    cnt += mergesort(arr, 0, len(arr) - 1)
    return cnt


print(reverse_pairs_optimal(arr))
