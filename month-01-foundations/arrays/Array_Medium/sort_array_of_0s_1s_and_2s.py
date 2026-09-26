# Better Solution
# TC : O(n)+O(n) => O(2n)
# SC : O(1)


nums = [2, 1, 2, 1, 1, 0, 0, 2, 0, 1, 1, 0]

n = len(nums)
cnt_0 = 0
cnt_1 = 0
cnt_2 = 0
for i in range(n):
    if nums[i] == 0:
        cnt_0 += 1
    elif nums[i] == 1:
        cnt_1 += 1
    else:
        cnt_2 += 1

for j in range(0, cnt_0):
    nums[j] = 0

for j in range(cnt_0, cnt_1 + cnt_0):
    nums[j] = 1

for j in range(cnt_1 + cnt_0, n):
    nums[j] = 2
print(nums)


# Optimal Solution
# Dutch National Flag algorithm
# nums = [2, 1, 2, 1, 1, 0, 0, 2, 0, 1, 1, 0]


def sort_array_0_1_2(nums):
    n = len(nums)
    low = 0
    mid = 0
    high = n - 1
    while mid <= high:
        if nums[mid] == 0:
            nums[mid], nums[low] = nums[low], nums[mid]
            low += 1
            mid += 1

        elif nums[mid] == 1:
            mid += 1

        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1

    return nums


print(sort_array_0_1_2(nums))
