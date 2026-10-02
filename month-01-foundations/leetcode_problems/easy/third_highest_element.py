class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        n = len(nums)
        max_val = nums[0]
        for i in range(n):
            max_val = max(max_val, nums[i])
        max_sec = float(-inf)
        for i in range(n):
            if nums[i] < max_val:
                max_sec = max(max_sec, nums[i])
        max_third = float(-inf)
        found = 0
        for i in range(n):
            if nums[i] < max_sec:
                max_third = max(max_third, nums[i])
                found = 1
        if found:
            return max_third
        return max_val


class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        first = second = third = float("-inf")
        for num in nums:
            if num == first or num == second or num == third:
                continue
            if num > first:
                third = second
                second = first
                first = num
            elif num > second:
                third = second
                second = num
            elif num > third:
                third = num

        if third == float("-inf"):
            return first
        return third
