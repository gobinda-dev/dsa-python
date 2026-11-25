# 34. Find First and Last Position of Element in Sorted Array
"""
Given an array of integers nums sorted in non-decreasing order, find the starting and ending position of a given target value.

If target is not found in the array, return [-1, -1].

You must write an algorithm with O(log n) runtime complexity.

"""


class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        low = 0
        high = n - 1
        start = -1
        end = -1

        while low <= high:
            mid = (low + high) // 2

            if nums[mid] == target:
                start = self.find_start(nums, 0, mid, target)
                end = self.find_end(nums, mid, n - 1, target)
                break

            elif nums[mid] > target:
                high = mid - 1

            else:
                low = mid + 1

        return [start, end]

    def find_start(self, nums, low, high, target):
        start = -1
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                start = mid
                high = mid - 1
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return start

    def find_end(self, nums, low, high, target):
        end = -1
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                end = mid
                low = mid + 1

            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return end
