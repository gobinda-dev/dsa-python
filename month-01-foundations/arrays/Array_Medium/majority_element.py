nums = [3, 3, 4, 5, 2, 1, 3, 3, 3, 0, 0, 0, 3, 3, 3]

# Brute Solution
# TC : O(n*n)
# SC : O(1)

n = len(nums)
for i in range(len(nums)):
    cnt = 0
    for j in range(i, len(nums)):
        if nums[i] == nums[j]:
            cnt += 1
    if cnt > n / 2:
        print(nums[i])


# Better Solution (Hashing Approach)
# TC : O(n)
# SC : (n)
def majority_elem(nums, n):
    hash = {}
    for i in range(n):
        if nums[i] in hash:
            hash[nums[i]] += 1
        else:
            hash[nums[i]] = 1
        if hash[nums[i]] > n / 2:
            return nums[i]


print(majority_elem(nums, n))


# Moore's Voting Algorithm
# First assign cnt =0
# go through the list element
# if the cnt is zero then select the current element as elem
# if the current element is equal to the elem then increase cnt by 1
#                                             else decrease cnt by 1

# continue this to find the dominant element in the array.
# After this go through the loop and find the total count for the dominant element and check the condition.

# TC : O(n) + O(n) -> O(2n)
# SC : O(1)


def moores_voting_algo(nums, n):
    cnt = 0
    for i in range(n):
        if cnt == 0:
            cnt = 1
            elem = nums[i]
        elif nums[i] == elem:
            cnt += 1
        else:
            cnt -= 1

    cnt_1 = 0
    for i in range(n):
        if nums[i] == elem:
            cnt_1 += 1

    if cnt_1 > n / 2:
        return elem
    return -1


print(moores_voting_algo(nums, n))
