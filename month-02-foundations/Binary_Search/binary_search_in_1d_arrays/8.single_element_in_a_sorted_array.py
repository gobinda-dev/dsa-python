arr = [1, 1, 2, 2, 3, 3, 5, 5, 6, 6, 7, 7, 8, 9, 9]


# Brute solution
def find_non_Duplicates(arr):
    n = len(arr)
    if n == 1:
        return arr[0]
    low = 0
    high = n - 1
    cnt = 0
    while low <= high:
        cnt += 1
        print(cnt)
        mid = (low + high) // 2

        if low == high:
            if arr[low] == arr[low - 1]:
                low = low + 1
                continue
            else:
                return arr[low]

        if arr[low] != arr[low + 1]:
            return arr[low]
        low = low + 2
    return -1


# print(find_non_Duplicates(arr))


def find_Element(arr):
    n = len(arr)
    if n == 1 or arr[0] != arr[1]:
        return arr[0]
    if arr[n - 1] != arr[n - 2]:
        return arr[n - 1]
    # Trimmed down the search space from 1 to n-2 to avoid extra edge cases.
    low = 1
    high = n - 2

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == arr[mid - 1]:
            if (mid - 1) % 2 == 0:
                low = mid + 1
            else:
                high = mid - 1

        elif arr[mid] == arr[mid + 1]:
            if mid % 2 == 0:
                low = mid + 1
            else:
                high = mid - 1

        else:
            return arr[mid]


print(find_Element(arr))


## After computing mid I can also replace if elif else condition by the following


def find_Element_striver(arr):
    n = len(arr)
    if n == 1 or arr[0] != arr[1]:
        return arr[0]
    if arr[n - 1] != arr[n - 2]:
        return arr[n - 1]
    # Trimmed down the search space from 1 to n-2 to avoid extra edge cases.
    low = 1
    high = n - 2

    while low <= high:
        mid = (low + high) // 2

        if arr[mid - 1] != arr[mid] and arr[mid] != arr[mid + 1]:
            return arr[mid]
        # we are in left
        if (arr[mid] == arr[mid - 1] and mid % 2 == 1) or (
            arr[mid] == arr[mid + 1] and mid % 2 == 0
        ):
            low = mid + 1

        # we are in right
        else:
            high = mid - 1


print(find_Element_striver(arr))
