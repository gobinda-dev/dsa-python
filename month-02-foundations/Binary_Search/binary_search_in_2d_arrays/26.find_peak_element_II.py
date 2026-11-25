nums = [[1, 2, 5, 1, 4, 5], [2, 9, 3, 2, 3, 2], [1, 7, 6, 0, 1, 3], [3, 6, 2, 3, 7, 2]]


def findPeak(nums):
    n, m = len(nums), len(nums[0])

    for i in range(n):
        for j in range(m):
            if i == 0:
                up = float("-inf")
                down = nums[i + 1][j]
            elif i == n - 1:
                up = nums[i - 1][j]
                down = float("-inf")
            else:
                up = nums[i - 1][j]
                down = nums[i + 1][j]

            if j == 0:
                left = float("-inf")
                right = nums[i][j + 1]
            elif j == m - 1:
                left = nums[i][j - 1]
                right = float("-inf")
            else:
                left = nums[i][j - 1]
                right = nums[i][j + 1]

            if nums[i][j] > max(up, down, left, right):
                return nums[i][j], [i, j]


print(findPeak(nums))


# Optimal Solution(Binary Search)

nums = [[1, 2, 5, 1, 4, 5], [2, 9, 3, 2, 3, 2], [1, 7, 6, 0, 1, 3], [3, 6, 2, 3, 7, 2]]


def findPeak_bs(nums):
    n, m = len(nums), len(nums[0])

    low = 0
    high = m - 1

    while low <= high:
        mid = (low + high) // 2

        row = findMax(nums, n, mid)
        left = nums[row][mid - 1] if mid > 0 else -1
        right = nums[row][mid + 1] if mid + 1 < m else -1

        if nums[row][mid] > left and nums[row][mid] > right:
            return [row, mid]

        elif nums[row][mid] > left:
            low = mid + 1
        else:
            high = mid - 1
    return [-1, -1]


def findMax(nums, n, mid):
    row = -1
    max_elem = 0
    for i in range(n):
        if nums[i][mid] > max_elem:
            row = i
            max_elem = max(max_elem, nums[i][mid])
    return row


print(findPeak_bs(nums))
