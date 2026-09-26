# Max consecutive ones

# TC : O(N)
# SC : O(1)
arr = [1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1]

count = 0
max_consecutive = 0

for x in arr:
    if x == 1:
        count += 1
        max_consecutive = max(max_consecutive, count)
    else:
        count = 0
print(max_consecutive)

