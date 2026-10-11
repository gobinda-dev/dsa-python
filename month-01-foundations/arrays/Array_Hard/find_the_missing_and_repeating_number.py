# Find the missing and repeating numbers from n sized array of integers which contains elements from 1 to n


# Brute Solution
# TC : O(n*n)
# SC : O(1)


arr = [4, 3, 6, 2, 1, 1]


def find_missing_repeating_numbers_brute(arr):
    n = len(arr)
    repeating = -1
    missing = -1
    for i in range(1, n + 1):
        cnt = 0
        for j in range(n):
            if arr[j] == i:
                cnt += 1
        if cnt == 2:
            repeating = i
        elif cnt == 0:
            missing = i
        if repeating != -1 and missing != -1:
            break

    return repeating, missing


# print(find_missing_repeating_numbers_brute(arr))


# Better SOlution
# TC : O(2*n) -> O(n)
# SC : O(n)


def find_missing_repeating_numbers_better(arr):
    n = len(arr)
    freq = {}
    for i in range(n):
        freq[arr[i]] = freq.get(arr[i], 0) + 1

    repeating_num = -1
    missing_val = -1
    for i in range(1, n + 1):
        if i in freq:
            if freq[i] > 1:
                repeating_num = i

        else:
            missing_val = i
    return repeating_num, missing_val


# print(find_missing_repeating_numbers_better(arr))


# Optimal Solution
# TC : O(n)
# SC : O(1)


arr = [4, 3, 6, 2, 1, 1]


def find_numbers(arr):
    # S- Sn -> x-y
    # S2-S2 -> x^2 - y^2

    n = len(arr)
    x = -1
    y = -1
    # x-y = S - SN
    # x+y = (sqr_S - sqr_SNum)/(x-y)
    S = 0
    S2 = 0
    for i in range(n):
        S += arr[i]
        S2 += arr[i] ** 2

    SN = n * (n + 1) / 2
    S2N = (n * (n + 1) * (2 * n + 1)) / 6
    val1 = S - SN
    val2 = S2 - S2N

    val2 = int(val2 / val1)

    x = (val1 + val2) / 2
    y = x - val1
    return int(x), int(y)


print(find_numbers(arr))


# Optimal Solution (XOR Approach )
# TC : O(n)
# SC : O(1)

arr = [4, 3, 6, 2, 1, 1]


def find_numbers_repeat_missing(arr):
    n = len(arr)
    xr = 0

    for i in range(n):
        xr = xr ^ arr[i]
        xr = xr ^ (i + 1)

    bitNo = 0
    while 1:
        if (xr & (1 << bitNo)) != 0:
            break
        else:
            bitNo += 1
    zero = 0
    one = 0

    for i in range(n):
        # Part of the one club
        if (arr[i] & (1 << bitNo)) != 0:
            one = one ^ arr[i]
        # Zeroth club
        else:
            zero = zero ^ arr[i]

    for i in range(1, n + 1):
        # Part of the one club
        if (i & (1 << bitNo)) != 0:
            one = one ^ i
        # Zeroth club
        else:
            zero = zero ^ i

    cnt = 0
    # Checking which one is the repeating and which one is missing
    for i in range(n):
        if arr[i] == zero:
            cnt += 1
    if cnt == 2:
        return [zero, one]
    return [one, zero]


print(find_numbers_repeat_missing(arr))
