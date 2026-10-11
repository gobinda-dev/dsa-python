# 4 Sum

# Brute Solution
# TC : O(n^4)
# SC : O(n)

arr = [1, 0, -1, 0, -2, 2]


def four_sum_brute(arr, target):
    n = len(arr)
    ls_set = set()
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                for l in range(k + 1, n):
                    total = arr[i] + arr[j] + arr[k] + arr[l]
                    if total == target:
                        ls = [arr[i], arr[j], arr[k], arr[l]]
                        ls.sort()
                        ls_set.add(tuple(ls))
    return ls_set


# print(four_sum_brute(arr, 0))


# Better Solution
"""
TC : O(n*n*n*log(m))
SC : O(n) + O(quads)*2      
     O(n) for the internal hash map that might end up storing n elements
     O(quads)*2 for storing uniques in a set and for returning the answer"""

arr = [1, 0, -1, 0, -2, 2]


def four_sum_better(arr, target):
    n = len(arr)
    tuple_set = set()
    for i in range(n):
        for j in range(i + 1, n):
            hash = {}
            for k in range(j + 1, n):
                total_3 = arr[i] + arr[j] + arr[k]
                fourth = target - total_3
                if fourth not in hash:
                    hash[arr[k]] = k
                else:
                    ls = [arr[i], arr[j], fourth, arr[k]]
                    ls.sort()
                    tuple_set.add(tuple(ls))
    return tuple_set


# print(four_sum_better(arr, 0))


# Optimal Solution
# TC : O(n*n*n)
# SC : O(no of quads)    Using space to return the problem not to solve the problem


arr = [5, 4, 1, 1, 2, 3, 2, 3, 1, 2, 4, 5, 4]


def four_sum_optimal(arr, target):
    n = len(arr)
    arr.sort()
    tuple_set = set()
    for i in range(n):
        if i > 0 and arr[i] == arr[i - 1]:
            continue
        for j in range(i + 1, n):
            if j > i + 1 and arr[j] == arr[j - 1]:
                continue
            k = j + 1
            l = n - 1

            while k < l:
                sum = arr[i]
                sum += arr[j]
                sum += arr[k]
                sum += arr[l]

                if sum == target:
                    ls = [arr[i], arr[j], arr[k], arr[l]]
                    tuple_set.add(tuple(ls))
                    k += 1
                    l -= 1
                    while k < l and arr[k] == arr[k - 1]:
                        k += 1
                    while k < l and arr[l] == arr[l + 1]:
                        l -= 1
                elif sum > target:
                    l -= 1

                else:
                    k += 1
    return tuple_set


print(four_sum_optimal(arr, 8))
