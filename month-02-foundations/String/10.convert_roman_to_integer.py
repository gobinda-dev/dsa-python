# TC : O(n)
# SC : O(1) # since we are using dictionary of constant space


def romanToInt(s: str) -> int:
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    num_val = 0
    n = len(s)

    for i in range(n - 1):
        if values[s[i]] >= values[s[i + 1]]:
            num_val += values[s[i]]
        else:
            num_val -= values[s[i]]
    if n != 0:
        num_val += values[s[n - 1]]

    return num_val


s = "MCMXCIV"
print(romanToInt(s))


def romanToInt_reversed(s: str) -> int:
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    prev = 0
    for char in reversed(s):
        curr = values[char]
        if curr < prev:
            total -= curr
        else:
            total += curr
        prev = curr
    return total


print(romanToInt_reversed(s))
