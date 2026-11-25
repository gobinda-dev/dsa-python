def myAtoi(s: str) -> int:
    i = 0
    n = len(s)
    sign = 1

    # Removing whitespaces
    while i < n and s[i] == " ":
        i += 1

    if i < n and s[i] == "-":
        sign = -1
        i += 1
    if i < n and s[i] == "+":
        i + 1
    num = 0
    check = 2**31
    while i < n and s[i].isdigit():
        digits = ord(s[i]) - ord("0")
        num = num * 10 + digits

        if num > (check - 1) and sign == 1:
            return check - 1
        if num > check and sign == -1:
            return -check
    return num * sign


s = "   -042"
s = "abc"
n = len(s)

# print(s[0:i])
# print(s[n - 1 : n])
# print(myAtoi(s))
for i in range(n):
    print("Char is ", s[i])
    print(s[0:i] + s[i + 1 : n])
