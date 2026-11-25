"""Python caps string-to-integer (and integer-to-string) 
   conversions at 4,300 digits
   by default to prevent denial-of-service slowdowns
"""
class Solution:
    def largestOddNumber(self, num: str) -> str:
        n = len(num)

        temp = int(num)
        for i in range(n - 1, -1, -1):
            if temp % 2 == 1:
                return f"{temp}"
            else:
                rem = temp % 10
                temp = (temp - rem) // 10
        return ""



import sys


class Solution:
    def largestOddNumber(self, num: str) -> str:
        n = len(num)
        # sys.set_int_max_str_digits(0)

        # temp = int(num)
        for i in range(n-1,-1,-1):
            if int(num[i])%2 == 1:
                return f"{num[:i+1]}"
        return ""
        

        
