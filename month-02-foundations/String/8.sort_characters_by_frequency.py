from collections import Counter


def frequencySort(s: str) -> str:
    counts = Counter(s)
    print(counts)

    return "".join(char * count for char, count in counts.most_common())


s = "tree"
print(frequencySort(s))
