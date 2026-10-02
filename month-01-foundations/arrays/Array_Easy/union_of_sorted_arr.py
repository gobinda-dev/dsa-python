# Brute solution
# TC : O(n1 + n2) + O(n)
# SC : O(n1 + n2)


# arr1 = [1, 1, 2, 3, 3, 45, 56, 67]
# arr2 = [2, 45, 66, 76, 79, 90]
# union = {}
# n1 = len(arr1)
# for i in range(n1):
#     if arr1[i] not in union:
#         union[arr1[i]] = i

# n2 = len(arr2)
# for i in range(n2):
#     if arr2[i] not in union:
#         union[arr2[i]] = n1 + i
# union.keys().sort()
# print(union.keys())


# Optimal (Two Pointer approach)
union_ = []
arr1 = [1, 1, 2, 3, 3, 45, 56, 67]
arr2 = [2, 45, 66, 76, 79, 90]
n1 = len(arr1)
n2 = len(arr2)

i = 0
j = 0
while i < n1 and j < n2:
    if arr1[i] < arr2[j]:
        if not union_ or union_[-1] != arr1[i]:
            union_.append(arr1[i])
        i += 1

    elif arr2[j] < arr1[i]:
        if not union_ or union_[-1] != arr2[j]:
            union_.append(arr2[j])
        j += 1
    else:  # when arr1[i] == arr2[j]
        if not union_ or union_[-1] != arr1[i]:
            union_.append(arr1[i])
        i += 1
        j += 1

# If the element of arr1 remains
while i < n1:
    if not union_ or union_[-1] != arr1[i]:
        union_.append(arr1[i])
    i += 1

while j < n2:
    if not union_ or union_[-1] != arr2[j]:
        union_.append(arr2[j])
    j += 1

print(union_)
