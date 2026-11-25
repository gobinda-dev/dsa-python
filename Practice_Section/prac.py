arr1 = [2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19]
arr2 = [2, 1, 4, 3, 9, 6]


def relativeSortArray(arr1, arr2):
    n = len(arr2)
    m = len(arr1)
    freq = {}
    temp = []

    for i in range(n):
        freq[arr2[i]] = 0
    for i in range(m):
        if arr1[i] in freq:
            freq[arr1[i]] = freq.get(arr1[i], 0) + 1
        else:
            temp.append(arr1[i])
    temp.sort()
    total_cnt = 0
    for elem, val in freq.items():
        for j in range(val):
            print(total_cnt)
            arr1[j + total_cnt] = elem
        total_cnt += val
    for i in range(len(temp)):
        arr1[total_cnt + i] = temp[i]
    return arr1


print(relativeSortArray(arr1, arr2))
