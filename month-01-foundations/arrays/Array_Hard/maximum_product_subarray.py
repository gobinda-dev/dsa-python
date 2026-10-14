arr = [2, 3, -2, 4, 5]

# Brute Solution
# TC : O(n*n)
# SC : O(1)


def max_product_brute(arr):
    n = len(arr)
    total = float("-inf")
    for i in range(n):
        product = 1
        for j in range(i, n):
            product *= arr[j]
            total = max(total, product)
    return total


print(max_product_brute(arr))

# Optimal SOlution

arr = [-2, 3, 4, -1, 0, -2, -3, 1, 4, 0, 4, 6, -1, 4, 7]


def max_product_optimal(arr):
    n = len(arr)
    max_product = float("-inf")
    prefix = 1
    suffix = 1
    for i in range(n):
        if prefix == 0:
            prefix = 1
        if suffix == 0:
            prefix = 1

        prefix *= arr[i]
        suffix *= arr[n - i - 1]
        max_product = max(max_product, max(prefix, suffix))
    return max_product


print(max_product_optimal(arr))
