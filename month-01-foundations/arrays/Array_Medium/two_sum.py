# Variety-1 -> tell yes if present and No if not present.
# Variety-2 -> tell the position(indexes) of the elements if present

arr = [2, 10, 5, 11, 6, 8]
target = 14
n = len(arr)

# Brute Solution
# TC : O(n*n)
# SC : O(1)

for i in range(n):
    found = 0
    for j in range(n):
        if i == j:
            continue
        if arr[i] + arr[j] == target:
            print(f"The elements {arr[i]} and {arr[j]} at indexes :", i, j)
            found = 1
    if found:
        break

# Better Solution
# TC : ~ O(n*n)
# SC : O(1)


arr = [2, 6, 5, 10, 8, 11]
target = 14
n = len(arr)
for i in range(n):
    for j in range(i + 1, n):
        if arr[i] + arr[j] == target:
            print(f"The elements {arr[i]} and {arr[j]} at indexes :", i, j)

# Optimal Solution (Hashing Approach)
# TC : O(n)
# SC : O(n)


arr = [4, 10, 5, 11, 1, 8]
target = 14
n = len(arr)

hash = {}
required = 0
found = "No"
for i in range(n):
    required = target - arr[i]
    hash[arr[i]] = i

    if required in hash:
        print(
            f"The elements {required} and {arr[i]} at indexes in the array : ",
            hash[required],
            i,
        )
        found = "Yes"


# Slightly Better Solution(Using Two Pointer Approach)

arr = [2, 8, 6, 5, 11]
arr.sort()
target = 14
n = len(arr)

left = 0
right = n - 1
found = "No"
cnt = 0
while left < right:
    cnt += 1
    sum = arr[left] + arr[right]
    if sum == target:
        found = "Yes"
        print("Yes")
        break
    elif sum < target:
        left += 1
    else:
        right -= 1
print(f"Yeah ! : {found}")
print(cnt)
