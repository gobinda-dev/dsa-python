# Brute Solution


# Optimal Solution
nums = [2, 1, 3, 2, 1, 0, 0, 5, 4, 2, 1]


# TC :
# SC :


def reverse(nums, start, end):
    while start < end:
        if nums[start] > nums[end]:
            nums[start], nums[end] = nums[end], nums[start]  # swap
            start += 1
            end -= 1
    return nums


# TC : O(n) + O(n) + O(n) => O(3n)
# SC :O(1) as we are not using any extra space
# But we are modifying the array


def next_permutation(nums):
    n = len(nums)
    index = -1
    # find the larger matced arr part in both the present array and the next permutation
    for i in range(n - 1, 0, -1):
        if nums[i - 1] < nums[i]:
            index = i - 1
            break
    if index == -1:
        reverse(nums, 0, n - 1)
        return nums
    for i in range(n - 1, index, -1):
        if nums[i] > nums[index]:
            nums[i], nums[index] = nums[index], nums[i]
            break
    reverse(nums, index + 1, n - 1)

    return nums


next_permutation(nums)
print(nums)
