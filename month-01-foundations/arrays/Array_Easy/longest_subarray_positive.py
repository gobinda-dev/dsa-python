# Brute solution

# TC : O(n*n)
# SC : O(1)

length = 0
sum_check = 3
arr = [1, 2, 3, 1, 1, 0, 1, 1, 4, 2, 3]
n = len(arr)
for i in range(n):
    sum = 0
    for j in range(i, n):
        sum += arr[j]
        if sum == sum_check:
            length = max(length, j - i + 1)
# print(length)


# Better Solution(Using Hashing approach)
# TC : O(nlog(n)) for ordered map
#      and O(n) for unordered map
# SC : O(n)
max_length = 0
k = 3
arr = [1, 2, 3, 1, 1, 1, 1, 2, 4, 2, 3]
n = len(arr)
hash = {}
sum = 0
for i in range(n):
    sum += arr[i]
    if sum == k:
        max_length = max(max_length, i + 1)
    remain = sum - k
    if remain in hash:
        length = i - hash[remain]
        max_length = max(max_length, length)

    hash[sum] = i


print(max_length)


# Optimal Solution (Two Pointer approach)
max_length = 0
k = 6
arr = [1, 2, 3, 1, 1, 1, 1, 2, 4, 2, 3]
n = len(arr)
left = 0
right = 0
sum = arr[0]
while right < n:
    while left <= right and sum > k:
        sum -= arr[left]
        left += 1

    if sum == k:
        max_length = max(max_length, right - left + 1)
    right += 1
    if right < n:
        sum += arr[right]

print(max_length)
