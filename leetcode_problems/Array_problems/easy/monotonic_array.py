# Much Cleaner version
class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        n = len(nums)
        direction = 0
        for i in range(1, n):
            if nums[i] > nums[i - 1]:
                direction = 1
                break
            if nums[i] < nums[i - 1]:
                direction = -1
                break
        for i in range(1, n):
            if direction == 1 and nums[i] < nums[i - 1]:
                return False
            if direction == -1 and nums[i] > nums[i - 1]:
                return False
        return True


# Best Optimal
# TC : O(n)
# SC : O(1)

def isMonotonic_optimal(nums):
    increasing = False
    decreasing = False
    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            increasing = True
        elif nums[i] < nums[i - 1]:
            decreasing = True

        if increasing and decreasing:
            return False
    return True
