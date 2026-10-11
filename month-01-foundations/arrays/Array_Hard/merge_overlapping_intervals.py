# Brute Solution
# TC : O(nlog(n)) + O(n)
# SC : O(n)

intervals = [[1, 3], [2, 6], [8, 9], [9, 11], [8, 10], [2, 4], [15, 18], [20, 23]]


def merge_intervals_brute(intervals):
    n = len(intervals)

    ans = []
    intervals.sort()
    print(intervals)
    for i in range(n - 1):
        if ans and intervals[i][0] <= ans[-1][1]:
            continue
        start = intervals[i][0]
        end = intervals[i][1]

        for j in range(i + 1, n):
            if intervals[j][0] <= end:
                end = max(end, intervals[j][1])
            else:
                break
        ans.append([start, end])
        if j == n - 1:
            start = intervals[j][0]
            end = intervals[j][1]
            ans.append([start, end])
    return ans


# print(merge_intervals_brute(intervals))
# Optimal Solution
# TC : O(n) + O(nlogn)
# SC : O(n)

def merge_intervals_optimal(intervals):
    n = len(intervals)
    intervals.sort()
    ans = []
    for i in range(n):
        if len(ans) == 0 or ans[-1][1] < intervals[i][0]:
            ans.append(intervals[i])
        else:
            ans[-1][1] = max(ans[-1][1], intervals[i][1])
    return ans


print(merge_intervals_optimal(intervals))
