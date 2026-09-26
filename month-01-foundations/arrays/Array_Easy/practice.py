arr = [1, 1, 0, 1, 1, 4, 1, 1, 1, 1, 0, 1]
n = len(arr)


def count_max_ones(arr, n):
    max_count = 0
    count = 0
    for i in range(n):
        if arr[i] == 1:
            count += 1
            max_count = max(count, max_count)
        else:
            count = 0

    return max_count


# print(count_max_ones(arr, n))

# Brute solution
# TC : O(N*N)
# SC : O(1)
miss_arr = [2, 3, 9, 4, 5, 6, 7, 8]
N = len(miss_arr)
n = 9
missing_value = -1
for i in range(1, n + 1):
    found = 0
    for j in range(0, N):
        if i == miss_arr[j]:
            found = 1
            break
    if found == 0:
        missing_value = i

print(missing_value)

# Better Solution(Hashing approach )
# TC : O(2n)
# SC : O(n)

miss_arr = [2, 1, 3, 4, 5, 6, 7, 8]
n = 9
N = len(miss_arr)
missing_value = -1
temp = [0] * 9



for x in miss_arr:
    temp[x - 1] = 1

for i in range(0, n):
    if temp[i] == 0:
        missing_value = i + 1
print(missing_value)


# Optimal Solution

# 1.) Sum Approach:
miss_arr = [2, 1, 3, 9, 5, 6, 7, 8]
n = 9
sum_total = n * (n + 1) / 2
sum_arr = 0
for x in miss_arr:
    sum_arr += x

missing_value = sum_total - sum_arr

print(int(missing_value))

# 2.) XOR Approach:
miss_arr = [2, 1, 3, 9, 5, 6, 7, 8]
n = 9
XOR_1 = 0
XOR_2 = 0
# for i in range(1, n + 1): # i->1,2,3,4,5,6,7,8,9
#     XOR_2 = XOR_2 ^ i

for i in range(0, n - 1):
    XOR_1 = XOR_1 ^ arr[i]
    XOR_2 = XOR_2 ^ (i + 1)
XOR_2 = XOR_2 ^ (i + 1)
missing_value_ = XOR_1 ^ XOR_2
print(missing_value_)
