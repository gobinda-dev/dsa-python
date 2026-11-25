nums = [1, 2, 6, 4, 5, 9]  # max->m and size ->n
threshold = 7

# Brute solution
# TC : O(m*n)


def divisorFind(nums, threshold):
    if threshold == len(nums):
        return max(nums)
    for divisor in range(1, max(nums) + 1):
        sum = 0
        for x in nums:
            if x / divisor == int(x / divisor):
                sum += x / divisor
            else:
                sum += x // divisor + 1
        if sum <= threshold:
            return divisor


print(divisorFind(nums, threshold))


# Optimal Approach (Binary Search)


class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        low = 1
        high = max(nums)

        while low <= high:
            mid = (low + high) // 2
            sum = 0

            for x in nums:
                div = x / mid
                if div == int(div):
                    sum += div
                else:
                    sum += int(div) + 1

            if sum <= threshold:
                high = mid - 1
            else:
                low = mid + 1
        return low
