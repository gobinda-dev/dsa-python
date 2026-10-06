# 3 Sum


# Brute Solution
# TC : O(n*n*n)
# SC : 2*O(no_of_triplets)

arr = [-1, 0, 1, 2, -1, -4]
n = len(arr)
triplets = set()
for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            if (arr[i] + arr[j] + arr[k]) == 0:
                ls = [arr[i], arr[j], arr[k]]
                ls.sort()
                ls = tuple(ls)
                if ls in triplets:
                    continue
                triplets.add(ls)
print(triplets)


# Better Solution(Hashing)
# TC : O(n*n*log(M))
# SC : O(n) + O(no of unique triplets)*2  twice because we are using a list also for each triplets elements

arr = [-1, 0, 1, 2, -1, -4]


def sum_of_3(arr):
    n = len(arr)
    triplets = set()

    for i in range(n):
        hash = {}
        for j in range(i + 1, n):
            ls = []
            third_ele = -(arr[i] + arr[j])
            if third_ele in hash:
                ls = [arr[i], arr[j], third_ele]
                ls.sort()
                ls = tuple(ls)
                triplets.add(ls)
            hash[arr[j]] = j
    return triplets


print(triplets)


# Optimal Solution(Two Pointer Approach)
# TC : O(nlogn + n*n)
# SC : O(no of unique triplets) for returning the answer 


arr = [-2, 2, 2, -1, -1, -2, 0, 2, 0, -1, 0, -2, 2]


def three_sum(arr):
    n = len(arr)
    ans = []
    arr.sort()
    for i in range(n):
        if i > 0 and arr[i] == arr[i - 1]:
            continue
        j = i + 1
        k = n - 1
        while j < k:
            total = arr[i] + arr[j] + arr[k]
            if total < 0:
                j += 1
            elif total > 0:
                k -= 1

            else:
                temp = [arr[i], arr[j], arr[k]]
                ans.append(temp)
                j += 1
                k -= 1
                while j < k and arr[j] == arr[j - 1]:
                    j += 1
                while j < k and arr[k] == arr[k - 1]:
                    k -= 1
    return ans


print(three_sum(arr))
