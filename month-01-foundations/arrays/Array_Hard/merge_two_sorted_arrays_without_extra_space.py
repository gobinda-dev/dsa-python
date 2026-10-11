# Merge two sorted arrays without extra space


# Brute Solution
# TC : O(2(n+m))
# SC : O(n+m)


arr1 = [1, 3, 5, 7]
arr2 = [0, 2, 4, 5]


def merge_sorted_arrays_brute(arr1, arr2):
    n = len(arr1)
    m = len(arr2)
    arr3 = []
    left = 0
    right = 0
    while left < n and right < m:
        if arr1[left] < arr2[right]:
            arr3.append(arr1[left])
            left += 1
        else:
            arr3.append(arr2[right])
            right += 1
    while left < n:
        arr3.append(arr1[left])
        left += 1
    while right < m:
        arr3.append(arr2[right])
        right += 1
    for i in range(len(arr3)):
        if i < n:
            arr1[i] = arr3[i]

        else:
            arr2[i - n] = arr3[i]
    return arr1, arr2


# print(merge_sorted_arrays_brute(arr1, arr2))


# Optimal Solution no 1 (Two pointer Approach)
# TC : O(min(n,m))+ O(nlogn) + O(mlogm)
# SC : O(1)

arr1 = [6, 8, 9, 10, 13]
arr2 = [0, 1, 3, 4, 5]


def merge_sorted_arrays_optimal(arr1, arr2):
    n = len(arr1)
    m = len(arr2)
    left = n - 1
    right = 0
    while left >= 0 and right < m:
        if arr1[left] > arr2[right]:
            arr1[left], arr2[right] = arr2[right], arr1[left]
            left -= 1
            right += 1
        else:
            break
    arr1.sort()
    arr2.sort()
    return arr1, arr2


print(merge_sorted_arrays_optimal(arr1, arr2))


# Optimal Solution no 2  (Using Gap Method)
# TC : O(log2(n+m)) + O(n+m)
# SC : O(1)


arr1 = [6, 8, 9, 10, 13]
arr2 = [0, 1, 3, 4, 5]


def swapIfgreater(arr1, arr2, ind1, ind2):
    if arr1[ind1] > arr2[ind2]:
        arr1[ind1], arr2[ind2] = arr2[ind2], arr1[ind1]


def merge_sorted_arrays_optimal_2(arr1, arr2):
    n = len(arr1)
    m = len(arr2)
    total_len = n + m

    gap = total_len / 2 + total_len % 2

    while gap > 0:
        left = 0
        right = left + gap
        while right < total_len:
            if left <= n and right >= n:
                # swapping arr1 and arr2
                swapIfgreater(arr1, arr2, left, right - n)

            elif left > n:
                # swapping arr2 and arr2
                swapIfgreater(arr2, arr2, left - n, right - n)

            elif right <= n:
                # swap arr1 and arr1
                swapIfgreater(arr1, arr1, left, right)
            left += 1
            right += 1
        if gap == 1:
            break
        else:
            gap = gap / 2 + gap % 2
