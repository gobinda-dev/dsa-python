s = "       the sky   is blue   "


def reversestring(s: str) -> str:
    ans = []
    s = s.strip()
    sp_cnt = 0
    for i in s:
        if i == " ":
            if sp_cnt == 0:
                ans.append(i)
            sp_cnt += 1
        else:
            ans.append(i)
            sp_cnt = 0
    return "".join(ans[::-1])


s = "       the sky   is blue   "


def reverseWords(s: str) -> str:
    word = []
    ans = []
    s = s.strip()
    for i in s:
        if i != " ":
            word.append(i)
        else:
            if len(word) != 0:
                ans.append("".join(word))
            word = []
    if len(word) != 0:
        ans.append("".join(word))
    return " ".join(ans[::-1])



print(reverseWords(s))


# Two pointer approach
class Solution:
    def reverseWords_(self, s: str) -> str:
        i = len(s) - 1 
        ans = []
        while i>=0:
            if s[i] ==" ":
                i-=1
                continue
            j = i
            while i>=0 and s[i]!=" ":
                i-=1
            ans.append(s[i+1:j+1])
        return " ".join(ans)