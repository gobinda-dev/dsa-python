# TC : O(n*n*k) where k <=26 so TC : O(n*n)
# SC : O(1)


def beautySum(s: str) -> int:
    n = len(s)
    total = 0
    for i in range(n - 1):
        freq = {s[i]: 1}
        max_ = 1
        min_ = 1
        for j in range(i + 1, n):
            freq[s[j]] = freq.get(s[j], 0) + 1
            values = freq.values()
            max_ = max(values)
            min_ = min(values)
            total += max_ - min_
    return total


s = "babad"
print(beautySum(s))


def beautySum_(s):
    n = len(s)
    total = 0

    for i in range(n):
        freq = [0] * 26
        freq[ord(s[i]) - ord("a")] += 1

        for j in range(i + 1, n):
            index = ord(s[j]) - ord("a")
            freq[index] += 1

            max_ = max(freq)
            min_ = min(x for x in freq if x > 0)
            total += max_ - min_
            print("\n", freq)
            print(total)
    return total


print(beautySum_(s))


def beautySum_II(s):

    n = len(s)
    total = 0

    for i in range(n):
        max_ = 0
        freq = [0] * 26
        for j in range(i, n):
            index = ord(s[j]) - ord("a")
            freq[index] += 1

            max_ = max(max_, freq[index])

            min_ = min(x for x in freq if x > 0)
            total += max_ - min_
            print("\n", freq)
            print(total)
    return total
