# Leader in the array  ie everything on the right should be smaller.


# TC : ~O(n*n)
# SC : O(n)

lead_num = []
nums = [23, 22, 12, 10, 9, 7, 4, 2]


def leaders_array(nums):
    cnt = 0
    n = len(nums)
    for i in range(n - 1):
        lead = 1
        for j in range(i + 1, n):
            cnt += 1
            if nums[i] < nums[j]:
                lead = 0
                break
        if lead:
            lead_num.append(nums[i])
    lead_num.append(nums[n - 1])
    print(cnt)
    return lead_num


print(leaders_array(nums))


# Better Solution (Two Pointer approach)


lead = []
nums = [23, 22, 12, 10, 9, 7, 4, 2]


def leader_array_better(nums):
    cnt = 0

    n = len(nums)
    for i in range(n - 1):
        left = i + 1
        right = n - 1
        leader = 1
        while left <= right:
            cnt += 1
            if nums[i] < nums[left] or nums[i] < nums[right]:
                leader = 0
                break

            left += 1
            right -= 1

        if leader:
            lead.append(nums[i])

    lead.append(nums[n - 1])
    print(cnt)

    return lead


print(leader_array_better(nums))

# Optimal Solution (Back Traversal Approach)
# TC : O(n)
# SC : O(n)

nums = [23, 22, 12, 10, 9, 7, 4, 2]
lead = []


def leaders_optimal_(nums):
    n = len(nums)
    max_nums = -1
    for i in range(n - 1, -1, -1):
        if nums[i] > max_nums:
            lead.append(nums[i])
        max_nums = max(max_nums, nums[i])

    return lead


print(leaders_optimal_(nums))
