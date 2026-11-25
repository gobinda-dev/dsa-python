s = "abca"
print(s)


def validPalindrome(s: str) -> bool:
    n = len(s)

    for i in range(n):
        sub_str = s[0:i] + s[i + 1 : n]

        if sub_str == sub_str[::-1]:
            return True
    return False


print(validPalindrome(s))

