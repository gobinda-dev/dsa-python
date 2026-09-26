# Left rotate the array by one

# TC: O(N)
# SC: O(1) as no extra memory or space is being used

# But We are using O(n) space to solve the problem in the algorithm even though the array is provided but we are using it.

arr = [1, 2, 3, 4, 5, 6, 7]

temp = arr[0]
n = len(arr)
for i in range(1, n):
    arr[i - 1] = arr[i]

arr[n - 1] = temp

print(arr)

arr1 = [3, 2, 1, 45, 6, 4, 3, 5, 4]
# Left rotate the array by k places .
# print(arr1)


def rotate_n(list_num, n_):
    num = len(list_num)
    k = n_ % num
    temp_aray = list_num[:k]

    for i in range(k, num):
        list_num[i - k] = list_num[i]
    # count = 0
    # for i in temp_aray:
    #     list_num[num - n + count] = i
    #     count += 1
    for i in range(num - k, num):
        list_num[i] = temp_aray[i - (num - k)]

    print(list_num)
    # for i in range(n):
    # list_num[num - n]


rotate_n(arr1, 10)


# Time Complexity to rotate the array by k will be O(n)
# Space Complextity will be the O(k)


# _____________________________________________________________________________________________________________________________________________
# Optimal Solution will have space complexity of O(1) But that of TC will become O(2n)


def reverse(arr, start, end):

    while start < end:
        arr[start], arr[end] = arr[end], arr[start]

        start += 1
        end -= 1
    return arr


arr_num = [2, 3, 4, 5, 6, 7, 8]


def rotate_optimal(list_num, num, k):
    k = k % num
    n = len(list_num)
    reverse(list_num, 0, k - 1)
    reverse(list_num, k, n - 1)
    reverse(list_num, 0, n - 1)
    return list_num


print(rotate_optimal(arr_num, 7, 15))
