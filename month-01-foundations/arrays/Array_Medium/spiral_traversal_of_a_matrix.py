# Spiral Traversal of the matrix
# T: O(n*m) # Look this with  "since we are storing the answer so the it will be another O(m*n) .Used vector<ans>"
# SC : O(1)


nums = [
    [1, 2, 3, 4, 5, 6],
    [20, 21, 22, 23, 24, 7],
    [19, 32, 33, 34, 25, 8],
    [18, 31, 36, 35, 26, 9],
    [17, 30, 29, 28, 27, 10],
    [16, 15, 14, 13, 12, 11],
]


def spiral_matrix(nums):

    n = len(nums)
    m = len(nums[0])
    top = 0
    right = m - 1
    left = 0
    bottom = n - 1

    while left <= right and top <= bottom:
        for i in range(left, right + 1):
            print(nums[top][i], end=" ")
        top += 1
        print("                 ")
        for i in range(top, bottom + 1):
            print(nums[i][right], end=" ")
        right -= 1
        print("                 ")
        if top <= bottom:
            for i in range(right, left - 1, -1):
                print(nums[bottom][i], end=" ")

            bottom -= 1
        print("                 ")
        if left <= right:
            for i in range(bottom, top - 1, -1):
                print(nums[i][left], end=" ")
            left += 1
        print("                 ")


spiral_matrix(nums)
