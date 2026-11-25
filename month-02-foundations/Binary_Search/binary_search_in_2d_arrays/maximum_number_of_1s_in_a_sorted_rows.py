mat = [[0, 1], [1, 0]]

# Brute Solution
# TC : O(n*m)
# SC : O(1)


def rowAndMaximumOnes(mat: List[List[int]]) -> List[int]:
    r, c = len(mat), len(mat[0])
    ans = [-1, -1]
    for i in range(r):
        cnt = 0
        for j in range(c):
            if mat[i][j] == 1:
                cnt += 1
        if cnt > ans[1]:
            ans = [i, cnt]
    return ans


print(rowAndMaximumOnes(mat))


mat = [
    [0, 0, 1, 1, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1],
]


def rowAndMaximumOnes_bs(mat: List[List[int]]) -> List[int]:
    n, m = len(mat), len(mat[0])
    max_cnt = 0
    indx = -1
    for i in range(n):
        cnt_ones = m - lowerBound_1s(mat[i], m)
        if cnt_ones > max_cnt:
            max_cnt = cnt_ones
            indx = i
    return [indx, max_cnt]


def lowerBound_1s(matrix, m):
    low = 0
    high = m - 1
    while low <= high:
        mid = (low + high) // 2
        if matrix[mid] >= 1:
            high = mid - 1
        else:
            low = mid + 1
    return low


print(rowAndMaximumOnes_bs(mat))
