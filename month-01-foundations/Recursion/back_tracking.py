# Print from n to 1 using backtracking
# def compute_result(i, n):
#     if i > n:
#         return
#     compute_result(i + 1, n)
#     print(i)


# compute_result(1, 3)

#  print from 1 to n using Backtracking
def compute_result(i, n):
    if i < 1:
        return
    compute_result(i - 1, n)
    print(i)


compute_result(3, 3)


# Parameterized recusrion
def result_(i, sum):
    if i < 1:
        print(sum)
        return

    result_(i - 1, sum + i)


n = int(input("Enter the integer number:"))
result_(n, 0)


# Functional recursion
def result_1(n):
    if n == 0:
        return 0
    return n + result_1(n - 1)


print(result_1(9))
    