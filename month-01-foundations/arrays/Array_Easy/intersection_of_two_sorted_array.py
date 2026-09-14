# Brute Solution
# TC : O(n1*n2)
# Sc : O(n2)


arr1 = [1, 2, 3, 3, 4, 5, 5, 6, 7, 8, 9]
arr2 = [2, 2, 3, 4, 5, 5, 7, 9]
n1 = len(arr1)
n2 = len(arr2)
vis_arr = [
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
]
inter_arr = []
for i in range(n1):
    for j in range(n2):
        if arr1[i] == arr2[j] and vis_arr[j] == 0:
            inter_arr.append(arr2[j])
            vis_arr[j] = 1
            break
        if arr2[j] > arr1[i]:
            break

print(inter_arr)

# Optimal Solution(Two Pointer Approach)
# TC : O(n1 + n2) In worst case
# SC : O(1)

arr1 = [1, 2, 3, 3, 4, 5, 5, 6, 7, 8, 9]
arr2 = [2, 2, 3, 4, 5, 5, 7, 9]
n1 = len(arr1)
n2 = len(arr2)
i = 0
j = 0
inter_ = []
while i < n1 and j < n2:
    if arr2[j] > arr1[i]:
        i += 1

    elif arr1[i] == arr2[j]:
        inter_.append(arr1[i])
        i += 1
        j += 1
    else:
        j += 1
print(inter_)
