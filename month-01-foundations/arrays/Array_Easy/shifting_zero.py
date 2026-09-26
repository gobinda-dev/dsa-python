# Shifting zeros to the end

arr = [0, 4, 0, 5, 8, 0, 0, 0, 3, 0, 0, 4, 0, 67, 0]

# Brute Force

# TC : O(n) + O(x) + O(n-x)  ~~O(2n)
# SC : O(x)
# where x is the number of zeros in the list or array

temp = []
n = len(arr)
for i in range(n):
    if arr[i] != 0:
        temp.append(arr[i])
non_z = len(temp)
for i in range(non_z):
    arr[i] = temp[i]

for i in range(non_z, n):
    arr[i] = 0

print(arr)


# Optimal solution :
# By swapping
# TC : O(x) + O(n-x) ~~ O(n)
# SP : O(1)


def optimal_shift_zeros(arr, n):
    j = -1
    for i in range(n):
        if arr[i] == 0:
            j = i
            break
    if j != -1:
        for i in range(j + 1, n):
            if arr[i] != 0:
                arr[i], arr[j] = arr[j], arr[i]
                j += 1
    return arr


print(optimal_shift_zeros(arr, n))
