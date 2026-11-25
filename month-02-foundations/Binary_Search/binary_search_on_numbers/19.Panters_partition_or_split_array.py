arr = [10, 20, 30, 50]
k = 2


def splitArray(nums: list[int], k: int) -> int:
    low = max(nums)
    high = sum(nums)

    while low <= high:
        mid = (low + high) // 2

        count_num = count_k(nums, mid)
        if count_num > k:
            low = mid + 1
        else:
            high = mid - 1
    return low


def count_k(nums, mid):
    cnt = 1
    panted_area = 0

    for x in nums:
        if (panted_area + x) <= mid:
            panted_area += x
        else:
            panted_area = x
            cnt += 1
    return cnt


print(splitArray(arr, k))
