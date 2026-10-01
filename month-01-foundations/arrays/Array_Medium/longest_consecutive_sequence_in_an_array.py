# Longest Consecutive Sequence in an array

nums = [102, 4, 100, 1, 101, 3, 2, 1, 1]


# Brute Solution
# TC : O(n*n)
#  SC : (1)


def longest_con_sequence(nums):
    n = len(nums)
    max_conse = 1
    for i in range(n):
        cnt = 1
        x = nums[i]
        while linear_search(nums, x + 1) == 1:
            x = x + 1
            cnt += 1
            max_conse = max(max_conse, cnt)

    return max_conse


def linear_search(nums, element):
    n = len(nums)

    for i in range(n):
        if nums[i] == element:
            return 1
    return 0


print(longest_con_sequence(nums))


# Better Solution
# TC : O(nlog(n)) + O(n)
# SC : O(1)

nums = [1, 67, 2, 101, 104, 105, 1, 1, 3, 2, 4, 4, 102, 67, 103]


def quick_sort(nums, low, high):
    if low < high:
        partition = f_index(nums, low, high)

        quick_sort(nums, low, partition - 1)
        quick_sort(nums, partition + 1, high)

    return nums


def f_index(nums, low, high):
    pivot = nums[low]
    i = low
    j = high

    while i < j:
        while i <= high - 1 and nums[i] <= pivot:
            i += 1

        while j >= low + 1 and nums[j] > pivot:
            j -= 1

        if i < j:
            nums[i], nums[j] = nums[j], nums[i]

    nums[low], nums[j] = nums[j], nums[low]

    return j


n = len(nums)
quick_sort(nums, 0, n - 1)


def longest_cons_sequence_better(nums):
    n = len(nums)
    print(nums)
    last_min = nums[0]
    cnt = 1
    longest = 1
    for i in range(0, n):
        if last_min == nums[i] - 1:
            cnt += 1
            last_min = nums[i]

        elif last_min != nums[i]:
            cnt = 1
            last_min = nums[i]
        longest = max(longest, cnt)

    return longest


print(longest_cons_sequence_better(nums))


# Optimal Solution
# set will take O(1) on average and best case but in worst case which is rare it will take O(n)
# TC : O(n) + O(2n) -> O(3n)
# SC : O(n) 

nums = [102, 4, 100, 1, 101, 3, 2, 1, 1]


def longest_cons_sequence_optimal(nums):
    n = len(nums)
    set_ = {}

    for i in range(n):
        set_.add(nums[i])
    longest = 1
    for x in set_:
        if x - 1 not in set:
            cnt = 1
            first_elem = x

            while first_elem + 1 in set:
                first_elem = first_elem + 1
                cnt += 1
            longest = max(cnt, longest)
    return longest 