# def canPlaceFlowers(flowerbed, n):  # My solution
#     m = len(flowerbed)
#     # for i in range(m):
#     #     if m == 1 and flowerbed[i] == 0:
#     #         return True
#     #     elif flowerbed[i] == 0:
#     #         if i==0 and flowerbed[i+1] == 0:
#     #             flowerbed[i] =1
#     #             n -=1
#     #         elif i==m-1 and flowerbed[i-1] == 0:
#     #             flowerbed[i] = 1
#     #             n -=1
#     #         elif i !=0 and i!=m-1 and flowerbed[i-1] == 0 and flowerbed[i+1] == 0:
#     #             flowerbed[i] = 1
#     #             n-=1

#     # return n <=0

#     previous = -1
#     if m == 1 and flowerbed[0] == 0:
#         return n <= 1

#     for i in range(m):
#         if flowerbed[i] == 1:
#             previous = flowerbed[i]
#             continue
#         else:
#             if i == 0 and flowerbed[i + 1] == 0:
#                 flowerbed[i] = 1
#                 n -= 1
#             elif i == m - 1 and previous == 0:
#                 flowerbed[i] = 1
#                 n -= 1
#             elif i != 0 and i != m - 1 and flowerbed[i + 1] == 0 and previous == 0:
#                 flowerbed[i] = 1
#                 n -= 1

#         previous = flowerbed[i]
#     return n <= 0


# New Optimized and cleanier version

# TC: O(m)
# SC: O(1)


class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        m = len(flowerbed)
        if n == 0:
            return True
        for i in range(m):
            if flowerbed[i] == 0:
                left_empty = i == 0 or flowerbed[i - 1] == 0
                right_empty = i == m - 1 or flowerbed[i + 1] == 0
                if left_empty and right_empty:
                    flowerbed[i] = 1
                    n -= 1
                    if n == 0:
                        return True
        return False


flowerbed = [1, 0, 0, 0, 1]
n = 1
solution1 = Solution()
print(solution1.canPlaceFlowers(flowerbed, n))
