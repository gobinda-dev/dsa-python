# Better Solution
# TC : O(n)
# SC : O(n)


def findDisappearedNumbers(nums):
    n = len(nums)
    temp = [0] * n
    ls = []
    for i in range(n):
        if temp[nums[i] - 1] == 1:
            continue
        temp[nums[i] - 1] = 1

    for i in range(n):
        if temp[i] == 0:
            ls.append(i + 1)
    return ls


# Optimal Solution
# TC : O(n
# SC : O(1))


def findDisappearedNumbers(nums):
    n = len(nums)
    temp = []
    for num in nums:
        index = abs(num) - 1
        nums[index] = -abs(nums[index])

    for i in range(n):
        if nums[i] > 0:
            temp.append(i + 1)
    return temp
