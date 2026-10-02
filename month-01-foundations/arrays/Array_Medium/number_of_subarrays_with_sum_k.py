# Bruet Solution
# TC : O(n*n)
# SC : O(1)

arr = [1, 2, 3, -3, 1, 1, 1, 4, 2, -3]


def number_subarray(arr, k):
    n = len(arr)
    total = 0
    sub_arr = 0
    for i in range(n):
        total = arr[i]

        for j in range(i, n):
            if j != i:
                total += arr[j]
            if total == k:
                sub_arr += 1
    return sub_arr


print(number_subarray(arr, 6))


# Better Solution(Hashing Approach)
# TC : O(n)
# SC : O(n)

arr = [1, 2, 3, -3, 1, 1, 1, 4, 2, -3]


def number_sub_array_better(arr, k):
    n = len(arr)
    hash = {}
    cnt_arr = 0
    total = 0
    for i in range(n):
        total += arr[i]
        if total not in hash:
            hash[total] = 1

        else:
            hash[total] += 1
        search = total - k
        if total != k and search in hash:
            cnt_arr += hash[search]

        elif total == k:
            cnt_arr += 1
    return cnt_arr


print(number_sub_array_better(arr, 7))

# Optimal Solution(Two Pointer Approach)
arr = [1, 2, 3, -3, 1, 1, 1, 4, 2, -3]
