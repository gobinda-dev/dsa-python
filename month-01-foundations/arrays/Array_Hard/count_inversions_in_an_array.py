arr = [5, 3, 2, 4, 1]


# Brute Solution
# TC : O(n*n)
# SC : O(1)


def count_inversions(arr):
    n = len(arr)
    cnt = 0
    for i in range(n - 1):
        for j in range(i + 1, n):
            if arr[i] > arr[j]:
                cnt += 1

    return cnt


# print(count_inversions(arr))

# Optimal Solution (Using Merge Sorting  Algorithm)

# TC : O(nlogn)
# SC : O(n)


arr = [6, 3, 4, 1, 4, 2, 4]


def mergesort(arr, low, high):
    cnt = 0
    if low >= high:
        return cnt
    mid = (low + high) // 2

    cnt += mergesort(arr, low, mid)  # left half
    cnt += mergesort(arr, mid + 1, high)  # right half
    cnt += merge(arr, low, mid, high)  # merging sorted halves
    return cnt


def merge(arr, low, mid, high):
    cnt = 0
    left = low
    right = mid + 1
    temp = []

    while left <= mid and right <= high:
        if arr[left] <= arr[right]:
            temp.append(arr[left])
            left += 1
        else:
            temp.append(arr[right])
            cnt += mid - left + 1
            right += 1

    while left <= mid:
        temp.append(arr[left])
        left += 1
    while right <= high:
        temp.append(arr[right])
        right += 1

    for i in range(low, high + 1):
        arr[i] = temp[i - low]

    return cnt


def count_inversion_optimal(arr):
    n = len(arr)
    return mergesort(arr, 0, n - 1)


print(count_inversion_optimal(arr))
