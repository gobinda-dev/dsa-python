# TC : O(1)
# SC : O(1)


def intToRoman(num: int) -> str:
    ans = []
    # to be divided by 10 each time to get the remainder
    # until we get 0 as a remainder.
    str_val = str(num)

    print("The number : ", num, f"The string value : {str_val}")
    n = len(str_val)
    thousands = ["", "M", "MM", "MMM"]

    hundreds = ["", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "MC"]

    tens = ["", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"]

    ones = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]

    ans = (
        thousands[num // 1000]
        + hundreds[(num % 1000) // 100]
        + tens[(num % 100) // 10]
        + ones[num % 10]
    )
    return ans


num = 1494

print(intToRoman(num))


# Using Greedy Algorith
def intToRoman_greedy(num):
    values = {
        1000: "M",
        900: "CM",
        500: "D",
        400: "CD",
        100: "C",
        90: "XC",
        50: "L",
        40: "XL",
        10: "X",
        9: "IX",
        5: "V",
        4: "IV",
        1: "I",
    }
    # 1994
    # 4
    # 90
    # 900
    # 1000
    ans = []
    for value, symbol in values.items():
        while num >= value:
            ans.append(symbol)
            num -= value
    return "".join(ans)


print(intToRoman_greedy(num))
