# Right rotate an array by 1

arr = [1, 2, 3, 4, 5, 6, 7, 8]
n = len(arr)
temp = arr[n - 1]
for i in range(n - 1, 0, -1):
    arr[i] = arr[i - 1]

arr[0] = temp
print(arr)


# Right rotate an array by k places
# TC : O(2n)
# SC : O(k)


arr = [1, 2, 3, 4, 5, 6, 7, 8]
n = len(arr)


def brute_solution(k):
    # storing the last k elements
    k = k % n
    temp = arr[n - k : n]

    # shifting the remaining element to the right
    for i in range(n - k - 1, -1, -1):
        # print("i : ", i)
        arr[i + k] = arr[i]
        # print(f"Assigning {arr[i]} to {arr[i + k]} at index {i + k}")

    # put temp at the beginning
    for i in range(k):
        arr[i] = temp[i]
    print(arr)


brute_solution(5)


# Optimal Solution
def reverse(arr, start, end):
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1


arr = [1, 2, 3, 4, 5, 6, 7, 8]
n = len(arr)
k = 5
k = k % n


def optimal(arr, n, k):
    reverse(arr, 0, n - 1)
    reverse(arr, 0, k - 1)
    reverse(arr, k, n - 1)


optimal(arr, n, k)
print(arr)
