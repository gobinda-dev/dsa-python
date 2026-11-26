def numberOfSubstrings(s: str) -> int:
    def countNumber(s):
        n = len(s)
        if n == 0:
            return 0
        char_l = {}

        for i in range(n):
            print(f"Till now : {char_l}")
            char_l[s[i]] = char_l.get(s[i], 0) + 1
            if "a" in char_l and "b" in char_l and "c" in char_l:
                print(f"Found all the element: {char_l} at index {i}")
                return n - i  
        return 0

    n = len(s)
    if n == 0:
        return 0

    total = 0
    for i in range(n - 1):
        total += countNumber(s[i:n])
        print(f"Total is {total} for the string {s[i:n]}")

    return total


s = "abcabc"

numberOfSubstrings(s)
