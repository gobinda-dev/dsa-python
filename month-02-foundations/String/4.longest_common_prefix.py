strs = ["flower", "flow", "flight"]

strs = [""]


def longestCommonPrefix(strs: list[str]) -> str:

    n = len(strs)
    min_len = min(map(len, strs))

    for i in range(min_len):
        for j in range(n - 1):
            if strs[0][i] != strs[j + 1][i]:
                return strs[0][:i]

    return strs[0][:min_len]


print(longestCommonPrefix(strs))
