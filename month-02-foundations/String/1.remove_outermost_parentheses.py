s = "(()())(())"
# Time Complexity : O(n) # lenth of the string
# Space Complexity : O(n)

def removeOuterParentheses(s: str) -> str:
    count = 0
    ans = []
    for i in s:
        if i == "(":
            if count > 0:
                ans.append(i)
            count +=1
        else:
            count -= 1
            if count > 0:
                ans.append(i)

    return "".join(ans)


removeOuterParentheses(s)
