# Count subarrays with xor as K
# TC : O(n*n)
# SC : O(1)
arr = [4, 2, 2, 6, 4]


def count_subarrays(arr, k):
    n = len(arr)
    cnt = 0
    for i in range(n):
        xor = 0
        for j in range(i, n):
            xor ^= arr[j]
            if xor == k:
                cnt += 1
    return cnt


print(count_subarrays(arr, 6))


# OPtimal Solution
# TC : O(n) or O(nlogn)
# SC : O(n)


arr = [4, 2, 2, 6, 4]


def count_subarrays_optimal(arr, k):
    n = len(arr)
    cnt = 0
    xr = 0
    freq = {}
    freq[xr] = freq.get(xr, 0) + 1
    for i in range(n):
        xr = xr ^ arr[i]
        x = xr ^ k
        cnt += freq.get(x, 0)
        freq[xr] = freq.get(xr, 0) + 1
    return cnt


print(count_subarrays_optimal(arr, 6))
