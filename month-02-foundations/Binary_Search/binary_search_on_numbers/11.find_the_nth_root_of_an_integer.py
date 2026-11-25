n = 4  # nth root
m = 16  # Integer value

# TC : O(m*n)


def find_nth_root(n, m):

    for i in range(1, m + 1):
        if find_val(i, n) == m:
            return i
        elif find_val(i, n) > m:
            break

    return -1


def find_val(i, n):
    ans = 1
    for j in range(n):
        ans *= i
    return ans


print(find_nth_root(n, m))

# Power exponential method
# TC : O(m*log[base 2]n)


# Binary Search Approach


def find_root(n, m):

    low = 1
    high = m
    while low <= high:
        mid = (low + high) // 2

        if find_val(mid, n) == m:
            return mid
        elif find_val(mid, n) > m:
            high = mid - 1
        else:
            low = mid + 1

    return -1


print(find_root(n, m))
