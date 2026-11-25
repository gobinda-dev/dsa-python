def isAnagram(s: str, t: str) -> bool:
    n = len(s)
    m = len(t)
    if n != m:
        return False
    if s == t:
        return True
    freq = {}
    for i in range(n):
        freq[s[i]] = freq.get(s[i], 0) + 1

    for i in range(n):
        if t[i] in freq:
            freq[t[i]] = freq.get(t[i], 0) - 1
        else:
            return False
    for i in range(n):
        if freq[s[i]] != 0:
            return False
    return True


def isAnagram_better(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1

    for char in t:
        if char not in freq:
            return False
        freq[char] -= 1

    return all(count == 0 for count in freq.values())


def isAnagram_optimal(s, t):
    if len(s) != len(t):
        return False
    freq = {}

    for char_s, char_t in zip(s, t):
        freq[char_s] = freq.get(char_s, 0) + 1
        freq[char_t] = freq.get(char_t, 0) - 1

    return all(count == 0 for count in freq.values())


s = "anagram"
t = "nagaram"
print(isAnagram_optimal(s, t))
s = "rat"
t = "car"
print(isAnagram(s, t))
