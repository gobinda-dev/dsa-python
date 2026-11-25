nums = [[1, 5, 7, 9, 11], [2, 3, 4, 5, 10], [9, 10, 12, 14, 16]]

# Brute Solution
# TC : O[(n*m) + (n*m)log(n*m) ~~ O(n*m)
# SC : O(n*m)


def findMedian(nums):
    arr = []
    n = len(nums)
    m = len(nums[0])
    for i in range(n):
        for j in range(m):
            arr.append(nums[i][j])
    arr.sort()
    return arr[n * m // 2]


print(findMedian(nums))


# Optimal Solution


def median(matrix: [[int]], m: int, n: int) -> int:
    # Write your code here.

    low = float("inf")
    high = float("-inf")

    for i in range(m):
        low = min(low, matrix[i][0])
        high = max(high, matrix[i][n - 1])
    req = m * n // 2
    while low <= high:
        mid = (low + high) // 2  # number in between min to max(inclusive)

        smallNum = findNum(matrix, mid)

        if smallNum <= req:
            low = mid + 1
        else:
            high = mid - 1
    return low


def findNum(matrix, mid):
    cnt = 0
    for arr in matrix:
        cnt += upperbound(arr, mid)
    return cnt


def upperbound(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2  # index

        if arr[mid] > target:
            high = mid - 1 
        else:
            low = mid + 1
    return low


print(median(nums, 3, 5))
