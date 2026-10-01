# Brute Solution
# TC : O((n*m)*(n+m)) + O(n*m)
# SC : O(n*m)


A = [[1, 1, 1, 1], [1, 1, 0, 1], [1, 1, 1, 1], [1, 1, 1, 0]]

row = 4
column = 4


def mark_row(r):

    for j in range(column):
        if A[r][j] != 0:
            A[r][j] = -1


def mark_column(c):
    for i in range(row):
        if A[i][c] != 0:
            A[i][c] = -1


def set_matrix_br(row, column):
    for i in range(row):
        for j in range(column):
            if A[i][j] == 0:
                mark_row(i)
                mark_column(j)


# Better Solution
# TC : O((n*m)+(n*m)) -> O(2*n*m)
# SC : O(n+m)

A = [[1, 1, 1, 1], [1, 0, 0, 1], [1, 1, 1, 1], [1, 1, 0, 1]]

row = 4
column = 4


def set_matrix_better(row, column):
    col_arr = [0] * column
    row_arr = [0] * row

    for i in range(row):
        for j in range(column):
            if A[i][j] == 0:
                col_arr[j] = 1
                row_arr[i] = 1

    for i in range(row):
        for j in range(column):
            if col_arr[j] == 1 or row_arr[i] == 1:
                A[i][j] = 0


# Optimal Solution
# TC : O(n*m) + O(n*m) + O(n) + O(m) -> ~ O(2*n*m)
# SC : O(1)

A = [[1, 1, 1, 1], [1, 1, 0, 1], [1, 1, 1, 1], [1, 1, 1, 0]]

row = 4
column = 4


def set_matrix_zero_optimal(row, column):

    # int col[m] = {0} : -> matrix[0][...]
    # int row[n] = {0} : -> matrix[...][0]

    col_0 = 1
    for i in range(row):
        for j in range(column):
            if A[i][j] == 0:
                A[i][0] = 0
                if j != 0:
                    A[0][j] = 0
                else:
                    col_0 = 0

    for i in range(1, row):
        for j in range(1, column):
            if A[i][j] != 0 and (A[0][j] == 0 or A[i][0] == 0):
                A[i][j] = 0

    if A[0][0] == 0:
        for j in range(column):
            A[0][j] = 0
    if col_0 == 0:
        for i in range(row):
            A[i][0] = 0


set_matrix_zero_optimal(row, column)

for i in range(row):
    print()
    for j in range(column):
        print(A[i][j], end=" ")
