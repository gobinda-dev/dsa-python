# Brute Solution
# TC : O(n*n)
# SC : O(1)

arr = [1, 1, -2, 3, 3, 4, 4]
n = len(arr)

for i in range(n):
    search = arr[i]
    cnt = 0
    for j in range(n):
        if arr[j] == search:
            cnt += 1
    if cnt == 1:
        result = search
        break

print(result)

# Better Solution
# TC : O(2n)
# SC : O(n)

arr = [1, 1, 5, 5, 56, 3, 3, 4, 4, 20, 20]
n = len(arr)
hash = {}
for i in range(n):
    if arr[i] in hash:
        hash[arr[i]] += 1
    else:
        hash[arr[i]] = 1

for x in hash.items():
    if x[1] == 1:
        num_once_appear = x[0]

print(num_once_appear)


# Optimal(Using XOR approach)
# TC : O(N)
# SC : O(1)


arr = [1, 1, 2, 2, 45, 3, 3, 4, 4]
n = len(arr)
XOR = 0

for i in range(n):
    XOR = XOR ^ arr[i]

print(XOR)
