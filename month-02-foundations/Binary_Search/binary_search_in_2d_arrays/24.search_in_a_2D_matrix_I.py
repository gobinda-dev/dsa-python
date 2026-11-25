mat = [[3, 4, 7, 9], [12, 13, 16, 18], [20, 21, 23, 29]]

target = 23

# Brute SOlution
# TC : O(n*m)
# SC : O(1)


def searchTarget(mat, target):
    n, m = len(mat), len(mat[0])

    for i in range(n):
        for j in range(m):
            if mat[i][j] == target:
                return i, j
    return -1


print(searchTarget(mat, 29))

mat = [[3, 4, 7, 9], [12, 13, 16, 18], [20, 21, 23, 29]]


# Better Solution(Binary Search)
# TC : O(log2(n))+O(log2(m))
# SC : O(1)


def searchTarget_bs(mat, target):
    n, m = len(mat), len(mat[0])
    low = 0
    high = n - 1
    while low <= high:
        mid = (low + high) // 2
        if mat[mid][0] <= target and mat[mid][m - 1] >= target:
            return bs(mat[mid], target)  # We are doing binary search only once.
        elif mat[mid][m - 1] < target:
            low = mid + 1
        else:
            high = mid - 1
    return False


def bs(arr, target):
    m = len(arr)

    low = 0
    high = m - 1
    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return True
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return False


print(searchTarget_bs(mat, 23))


# Second Method


def searchTarget_bs_method2(mat, target):
    n, m = len(mat), len(mat[0])

    low = 0
    high = n * m - 1

    while low <= high:
        mid = (low + high) // 2

        row = mid // m
        col = mid % m

        if mat[row][col] == target:
            return True, row, col
        elif mat[row][col] < target:
            low = mid + 1
        else:
            high = mid - 1
    return False


print(searchTarget_bs_method2(mat, 20))
