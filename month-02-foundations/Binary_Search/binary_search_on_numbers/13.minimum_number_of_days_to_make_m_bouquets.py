import copy

bloomDay = [7, 7, 7, 7, 13, 11, 12, 7]

m = 3
k = 1

bloomDay = [1, 10, 3, 10, 2]


def findDays(bloomDay, m, k):
    n = len(bloomDay)
    flow_num = m * k

    if flow_num > len(bloomDay):
        return -1
    elif flow_num == len(bloomDay):
        return max(bloomDay)

    temp = copy.deepcopy(bloomDay)
    ans = min(bloomDay)
    for i in range(n):
        if i == 0:
            sub = min(bloomDay)
        else:
            sub = 1
            ans += 1
        for j in range(n):
            if temp[j] != 0:
                temp[j] -= sub
        made = check_min(temp, m, k)
        print(i, ":", ans, "\n", temp, "made", made, "\n")
        if made == m:
            return ans

    return ans

    # for i in range(n):


def check_min(temp, m, k):
    made = 0
    cnt = 0
    for i in range(len(temp)):
        if temp[i] == 0:
            cnt += 1
            if cnt == k:
                made += 1
                print("fxn", made, cnt)
                cnt = 0
        else:
            cnt = 0
    return made


# print(findDays(bloomDay, m, k))


# Better Solution


bloomDay = [7, 7, 7, 7, 13, 11, 12, 7]

m = 3
k = 2


def findDays_(bloomDay, m, k):
    n = len(bloomDay)
    total_num = m * k

    if total_num > len(bloomDay):
        return -1
    elif total_num == len(bloomDay):
        return max(bloomDay)

    # range min to max

    for i in range(min(bloomDay), max(bloomDay) + 1):
        cnt = 0
        no_of_bouque = 0
        ans = i
        for j in range(n):
            if bloomDay[j] <= i:
                cnt += 1
            else:
                no_of_bouque += cnt // k
                cnt = 0
        no_of_bouque += cnt // k  # Edge case :
        if no_of_bouque >= m:
            return ans


print(findDays_(bloomDay, m, k))

# Optimal Solution


def findDays_optimal(bloomDay, m, k):
    n = len(bloomDay)
    total_num = m * k

    if total_num > len(bloomDay):
        return -1
    elif total_num == len(bloomDay):
        return max(bloomDay)

    low = min(bloomDay)
    high = max(bloomDay)

    while low <= high:
        mid = (low + high) // 2
        num = possible_check(bloomDay, mid, m, k)
        if num < m:
            low = mid + 1
 
        else:
            high = mid - 1
    return low


def possible_check(bloomDay, mid, m, k):
    num_boque = 0
    num_bloom = 0
    for i in range(len(bloomDay)):
        if bloomDay[i] == 0:
            num_bloom += 1
        else:
            num_boque = +num_bloom // k
            num_bloom = 0

    num_boque += num_bloom // k
    return num_boque


findDays_optimal(bloomDay, m, k)
