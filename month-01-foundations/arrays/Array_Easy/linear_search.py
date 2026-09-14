arr = [18, 34, 45, 35, 65, 66, 43, 78]
num = 78


def linear_search(arr, num):
    n = len(arr)
    for i in range(n):
        if arr[i] == num:
            return i
    return -1


print(linear_search(arr, num))
