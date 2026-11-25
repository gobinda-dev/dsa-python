"""Given an integer array nums sorted in non-decreasing order, return an array of the squares of each number sorted in non-decreasing order.

 

Example 1:

Input: nums = [-4,-1,0,3,10]
Output: [0,1,9,16,100]
Explanation: After squaring, the array becomes [16,1,0,9,100].
After sorting, it becomes [0,1,9,16,100].
Example 2:

Input: nums = [-7,-3,2,3,11]
Output: [4,9,9,49,121] """
 



class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)

        left = 0
        right = n-1
        sqr = [0]*n

        for i in range(n-1,-1,-1):

            left_squares = nums[left]**2
            right_squares = nums[right]**2

            if left_squares > right_squares:
                sqr[i] = left_squares
                left +=1
            else:
                sqr[i] = right_squares
                right -=1
        
        return sqr
