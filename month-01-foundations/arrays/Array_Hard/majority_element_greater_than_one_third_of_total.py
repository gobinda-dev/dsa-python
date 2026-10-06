# Majority element in the array greater than n/3 times
# TC : O(n*n)
# SC : O(1)


arr = [1, 1, 1, 3, 3, 2, 2, 2]


def majority_element_2(arr):
    hash = {}
    n = len(arr)
    for i in range(n):
        if len(hash) == 0 or arr[i] not in hash:
            cnt = 0
            for j in range(n):
                if arr[j] == arr[i]:
                    cnt += 1
            if cnt > n / 3:
                hash[arr[i]] = cnt
        if len(hash) == n / 3:
            break
    return hash.keys()


# Better Solution(Hashing Approach)
def majority_elements_better(arr):
    n = len(arr)
    ls = []
    hash = {}
    cnt = 0
    for i in range(n):
        if arr[i] in hash:
            hash[arr[i]] += 1
            cnt = hash.get(arr[i], 0)
        else:
            hash[arr[i]] = 1
            cnt = 1
        if cnt > n / 3:
            ls.append(arr[i])
    return ls


print(majority_elements_better(arr))

# Optimal Solution
# TC : O()
# SC : O()
arr = [2, 1, 1, 3, 1, 5, 4, 3]


def majority_elements_optimal(arr):
    cnt1 = 0
    cnt2 = 0
    ele1 = float("-inf")
    ele2 = float("-inf")
    n = len(arr)
    for i in range(n):
        if cnt1 == 0 and arr[i] != ele2:
            cnt1 = 1
            ele1 = arr[i]
        elif cnt2 == 0 and arr[i] != ele1:
            cnt2 = 1
            ele2 = arr[i]
        elif ele1 == arr[i]:
            cnt1 += 1
        elif ele2 == arr[i]:
            cnt2 += 1
        else:
            cnt1 -= 1
            cnt2 -= 1
    cnt1 = 0
    cnt2 = 0
    min_cnt = int(n / 3 + 1)
    ls = []
    for i in range(n):
        if arr[i] == ele1:
            cnt1 += 1
        if arr[i] == ele2:
            cnt2 += 1
    if cnt1 >= min_cnt:
        ls.append(ele1)
    if cnt2 >= min_cnt:
        ls.append(ele2)
    return ls


print(majority_elements_optimal(arr))
