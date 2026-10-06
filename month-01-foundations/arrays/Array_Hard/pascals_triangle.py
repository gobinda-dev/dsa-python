# Three Version of the question
"""
1) Find the elements in the pascals triangel given the row r and column

2) Print the entire row elements given the row n

3) Given N print the entire pascals triangle

"""


# 1st solution (using formula NcR) -> given row r and column c the element will be (r-1)C(c-1)
# TC : O(r)
# SC : O(1)


def NcR(n, r):
    result = 1
    for i in range(r):
        result *= n - i
        result /= i + 1
    return int(result)


print(NcR(4, 1))


# 2nd solution (using the formula(brute) and using pattern (better))


def display_row(row):

    ans = 1
    # print(ans, end=" ")
    row_elem = []
    row_elem.append(1)
    for col in range(1, row):
        ans *= row - col
        ans /= col
        row_elem.append(int(ans))
        # print(int(ans), end=" ")
    return row_elem


display_row(16)


# 3rd solution ()
# Tc : O(n*n)
# SC :

n = 6  # number of rows


def display_pascal_triangle(n):
    ans = []
    for i in range(1, n + 1):
        ans.append(display_row(i))
    return ans


print(display_pascal_triangle(n))
