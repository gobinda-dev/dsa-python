"""
Problem: Two Sum (LC #1)
Link: https://leetcode.com/problems/two-sum/
Difficulty: Easy
Pattern: HashMap — Frequency/Complement lookup
Time: O(n) | Space: O(n)
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}  # {value: index}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []


# APPROACH:
# For each number, check if its complement (target - num) exists in seen.
# If yes: found pair. If no: add current number to seen.
# One pass, O(n) time.
# ALTERNATIVES CONSIDERED:
# Brute force: O(n²) — check all pairs
# Sorting + two pointers: O(n log n) — doesn't return original indices
# EDGE CASES:
# - Guaranteed exactly one solution per problem statement
# - Same number used twice: complement == num; handled since we check seen BEFORE adding
