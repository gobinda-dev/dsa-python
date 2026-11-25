mat = [
    [1, 4, 7, 11, 15],
    [2, 5, 8, 12, 19],
    [3, 6, 9, 16, 22],
    [10, 13, 14, 17, 24],
    [18, 21, 23, 26, 30],
]

# Better Solution
# TC : O(n*log2(m))
# SC : O(1)


def findElement(mat, target):

    # for i in range(len(mat)):
    #     for j in range(len(mat)):
    #         if mat[i][j] == target:
    #             return [i, j]

    # return [-1, -1]
    for i in range(len(mat)):
        indx = bs(mat[i], i, target)
        if indx != -1:
            return indx
    return [-1, -1]


def bs(arr, i, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return [i, mid]
        elif arr[mid] > target:
            high = mid - 1
        else:
            low = mid + 1
    return -1


print(findElement(mat, 16))

mat = [
    [1, 4, 7, 11, 15],
    [2, 5, 8, 12, 19],
    [3, 6, 9, 16, 22],
    [10, 13, 14, 17, 24],
    [18, 21, 23, 26, 30],
]

# Optimal Solution


def findTagetIndex(mat, target):
    n, m = len(mat), len(mat[0])

    row = 0
    col = m - 1

    while row < n and col >= 0:
        if mat[row][col] == target:
            return [row, col]
        elif mat[row][col] > target:
            col -= 1
        else:
            row += 1
    return [-1, -1]


print(findTagetIndex(mat, 23))
