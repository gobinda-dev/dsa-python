def findPossibleCombination(num, rep):
    dp = [0] * (rep + 1)

    limit = 4 if num == 7 or num == 9 else 3

    dp[0] = 1

    for i in range(1, rep + 1):
        for j in range(1, min(i, limit) + 1):
            dp[i] += dp[i - j]

    return dp[rep]


def countTexts(pressedKeys: str) -> int:
    print("The Pressed Keys is : ", pressedKeys)

    temp = pressedKeys[0]
    cnt = 0
    combination = 1

    MOD = 10**9 + 7
    for char in pressedKeys:
        if char == temp:
            temp = char
            cnt += 1
        else:
            combination *= findPossibleCombination(int(temp), cnt)
            temp = char
            cnt = 1
    combination *= findPossibleCombination(int(temp), cnt)
    combination %= MOD
    return combination


pressedKeys = "222222222222222222222222222222222222"
print(countTexts(pressedKeys))
