# A Min-Heap only guarantees one strict rule: The parent node must be smaller than its children.


import heapq

station = [1, 13, 17, 23]
k = 7


# Brute Solution
# TC : O(k*n + n)
# SC : O(n-1)


def findMaxDistance(station, k):
    n = len(station)
    placed = [0] * (n - 1)

    for gas in range(1, k + 1):
        max_distance = -1
        maxindx = -1

        for i in range(n - 1):
            diff = station[i + 1] - station[i]
            section = diff / (placed[i] + 1)
            if section > max_distance:
                max_distance = section
                maxindx = i
        placed[maxindx] += 1

    max_ans = -1
    for i in range(n - 1):
        diff = station[i + 1] - station[i]
        section = diff / (placed[i] + 1)
        max_ans = max(section, max_ans)

    return max_ans


print(findMaxDistance(station, k))


# Better solution(using heapq module in python)[priority queue in C]
# TC : O((N+K)logN)
# SC : O(N)


station = [1, 13, 17, 23]
k = 7


def minimizeMaxDistance(station, k):
    n = len(station)
    pq = []
    for i in range(n - 1):  # O(NlogN)
        gap = float(station[i + 1] - station[i])
        heapq.heappush(pq, (-gap, gap, 1))

    for _ in range(1, k + 1):  # O(Klog(N))
        curr_max_neg, original_gap, segments = heapq.heappop(pq)

        new_segments = segments + 1

        new_section_len = original_gap / new_segments

        heapq.heappush(pq, (-new_section_len, original_gap, new_segments))

    return -pq[0][0]


minimized_max = minimizeMaxDistance(station, k)
print(minimized_max)


# Optimal Solution(Binary Search)
station = [1, 2, 3, 4, 5]
k = 4


def numOfgasStationrequired(dist, arr):
    cnt = 0
    for i in range(1, len(arr)):
        gap = arr[i] - arr[i - 1]
        p, q = dist.as_integer_ratio()
        required = (gap * q + p - 1) // p - 1
        cnt += required
    return cnt


def minimiseMaxDistance(arr: [int], k: int) -> float:
    # Write your code here.
    n = len(arr)
    low = 0.0
    high = 0.0
    for i in range(n - 1):
        high = max(high, float(arr[i + 1] - arr[i]))

    for _ in range(80):
        mid = (low + high) / 2.0

        cnt = numOfgasStationrequired(mid, arr)
        if cnt > k:
            low = mid
        else:
            high = mid
    return high
