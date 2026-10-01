# Brute Solution
# TC : O(n*n)
# SC : O(n*n)

Matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
n = len(Matrix)
print(n)
arr = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]

for i in range(n):
    for j in range(n):
        arr[j][n - 1 - i] = Matrix[i][j]


# OPtimal SOlution
# TC : O(n/2+n/2) + O(n*n/2)
# SC : O(1)
Matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
n = len(Matrix)


def rotate_matrix_optimal(Matrix):
    n = len(Matrix)

    for i in range(n - 1):
        for j in range(i + 1, n):
            Matrix[i][j], Matrix[j][i] = Matrix[j][i], Matrix[i][j]

    for x in Matrix:
        reverse(x, 0, n - 1)

    return Matrix


def reverse(nums, start, end):
    while start < end:
        nums[start], nums[end] = nums[end], nums[start]
        start += 1
        end -= 1
    return nums


rotate_matrix_optimal(Matrix)
