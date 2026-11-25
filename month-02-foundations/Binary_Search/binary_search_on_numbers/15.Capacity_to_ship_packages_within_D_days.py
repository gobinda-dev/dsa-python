weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
d = 5


# Brute Solution:
def leastCapacity(weights, d):
    for i in range(max(weights), sum(weights)):
        daysReq = calc_days(weights, i)
        if daysReq <= d:
            return i


def calc_days(weights, capacity):
    total = 0
    cnt = 0
    required = capacity
    for x in weights:
        required = required - total
        if total <= capacity and x <= required:
            total += x
        else:
            required = capacity
            total = x
            cnt += 1
    if total <= capacity:
        cnt += 1

    """
    load = 0
    day = 1
    for x in weights:
        if (load+x)>capacity :
            day+=1
            load = wt[i]
        else:
            load += x       
    """

    return cnt


print(leastCapacity(weights, d))
