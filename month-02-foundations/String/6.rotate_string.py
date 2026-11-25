def rotateString(s: str, goal: str) -> bool:
    n = len(s)
    ans = False
    for i in range(n):
        print("Outer", i)
        left = i
        right = 0
        for j in range(n):
            if left >= n:
                left = 0
            print(left, right, i, j)
            print(s[left], goal[right])
            if s[left] == goal[right]:
                left += 1
                right += 1
                ans = True
            else:
                ans = False
                break
        if ans:
            return ans
    return ans


s = "abcde"
goal = "bcdea"
print(rotateString(s, goal))
