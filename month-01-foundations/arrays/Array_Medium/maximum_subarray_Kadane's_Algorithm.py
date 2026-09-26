nums = [5, -2, -3, 4, -1, 4, -1, -3, 2, -1]
# Brute Solution

# TC: O(n * n)
# SC: O(1)

max_sum = nums[0]
for i in range(len(nums)):
    sum = 0
    for j in range(i, len(nums)):
        sum += nums[j]
        max_sum = max(sum, max_sum)
print(max_sum)


# Kadane's Algorithm
# Optimal Solution
nums = [5, -2, -3, 4, -1, 4, -1, 2, -1]
max_sum = nums[0]
sum = 0
for i in range(len(nums)):
    if sum == 0:
        start = i
    sum += nums[i]
    if sum > max_sum:
        max_sum = sum
        arr_start = start
        arr_end = i
    sum = max(sum, 0)

print(max_sum)
print(nums[arr_start : arr_end + 1])
