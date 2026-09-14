# Finding the missing values in between the numbers 1 and N

# Brute Solution
# TC : O(N*N)
# SC : O(1)
arr = [1, 2, 3, 4, 8, 7, 5]
N = 8


def missing_val(arr, N):
    for i in range(1, N + 1):
        found = 0
        for j in range(N - 1):
            if arr[j] == i:
                found = 1

                break
        if found == 0:
            return i


print(missing_val(arr, N))
# Better Solution:(Hashing approach )

# arr = [1, 2, 3, 4, 6, 7, 8]
# N = 8
# hash = []
# for i in range(N):
#     hash.append(0)

# for i in range(N - 1):
#     if arr[i] == i + 1:
#         hash[i] = 1
# if arr[-1] == N:
#     hash[-1] = 1
# for i in range(N):
#     if hash[i] == 0:
#         missing_value = i
# print(missing_value)


# Optimal Solution

# Sum approach
# TC: O(N)
# SC: O(1)
arr = [1, 2, 3, 4, 5, 6, 7, 8, 10]
N = 10
sum_1 = N * (N + 1) / 2
sum_2 = 0
for i in range(N - 1):
    sum_2 += arr[i]

missing_num = sum_1 - sum_2
print(int(missing_num))

# XOR approach
# This is more prefered approach than that of sum when the array sizs become large.
# TC : O(N)
# SC : O(1)
arr = [1, 2, 4, 5, 6, 7, 8, 9, 10]
N = 10
XOR_1 = 0
XOR_2 = 0

for i in range(N - 1):
    XOR_1 = XOR_1 ^ (i + 1)

    XOR_2 = XOR_2 ^ arr[i]
XOR_1 = XOR_1 ^ N

missing = XOR_1 ^ XOR_2
print(missing)
