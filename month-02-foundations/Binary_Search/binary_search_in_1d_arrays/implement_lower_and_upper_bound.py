# Lower Bound
# TC : O(log[2]n) ie log of base 2 n
# SC : O(1)

arr = [1, 2, 3, 3, 5, 8, 8, 10, 10, 11]


def lower_bound(arr, target):
    n = len(arr)
    ans = n
    low = 0
    high = n - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] >= target:
            ans = mid
            high = mid - 1
        else:
            low = mid + 1
    return ans


print(lower_bound(arr, 8))


# Upper Bound
# TC : O(log[2]n)
# SC : O(1)

nums = [2, 3, 6, 7, 8, 8, 11, 11, 11, 12]


def upper_bound(nums, target):
    n = len(nums)
    low = 0
    high = n - 1
    ans = n
    while low <= high:
        mid = (low + high) // 2

        if nums[mid] > target:
            ans = mid
            high = mid - 1
        else:
            low = mid + 1
            

    return ans


print(upper_bound(nums, 8))
