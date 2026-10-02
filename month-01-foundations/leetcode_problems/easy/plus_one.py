class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        n = len(digits)
        digit = 0
        all_nine = 1
        for i in range(n):
            if digits[i] != 9:
                all_nine = 0
            digit = digit * 10 + digits[i]
        result = digit + 1

        for i in range(n):
            last_element = result % 10
            result = result // 10
            digits[i] = last_element

        if all_nine:
            last_element = result % 10
            result = result // 10
            digits.append(last_element)
            start = 0
            end = n
            while start < end:
                digits[start], digits[end] = digits[end], digits[start]
                start += 1
                end -= 1
        else:
            start = 0
            end = n - 1
            while start < end:
                digits[start], digits[end] = digits[end], digits[start]
                start += 1
                end -= 1

        return digits
