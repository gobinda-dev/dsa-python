# Given a integer number return the integer sqrt of the number


# Linear approach
# TC : O(n)
# SC : O(1)

n = 23


def findSqrt(n):
    ans = 0
    for i in range(n + 1):
        if i * i <= n:
            ans = i
        else:
            return ans
    return ans


# print(findSqrt(n))


# Binary Search Implementation
# TC : O(log(2)n)
# SC : O(1)
def find_Sqrt_number(n):
    low = 1
    high = n
    ans = 1
    while low <= high:
        mid = (low + high) // 2

        if mid * mid <= n:
            ans = mid
            low = mid + 1
        else:
            high = mid - 1
    return ans


print(find_Sqrt_number(n))
