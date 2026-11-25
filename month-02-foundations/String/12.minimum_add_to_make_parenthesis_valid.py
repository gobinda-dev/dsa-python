s = "())"
s = "((("
s = "()))(("
s = "(()())(("


def minAddToMakeValid(s: str) -> int:
    open_ = 0
    add = 0

    for char in s:
        if char == "(":
            open_ += 1

        if char == ")":
            if open_ > 0:
                open_ -= 1
            else:
                add += 1
    return open_ + add


print(minAddToMakeValid(s))
