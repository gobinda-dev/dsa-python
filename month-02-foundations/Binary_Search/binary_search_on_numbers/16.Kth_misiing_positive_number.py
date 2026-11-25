arr = [1, 2, 3, 4]


def findMissingvalues(arr, k):

    for i in range(len(arr)):
        if arr[i] <= k:
            k += 1
        else:
            break
    return k


print(findMissingvalues(arr, 1))
