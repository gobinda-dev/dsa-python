# count = 0


# def print_result():
#     global count
#     if count == 4:
#         return 0
#     print(count)
#     count =count + 1
#     print_result()

# print_result()

# Better
# def result(count):
#     if count ==5:
#         return
#     print(count)
#     result(count + 1)
#     print("Hello World")
# def print_name(count, n):
#     if count > n:
#         return
#     print("")
#     print_name(count + 1, n)

# print_name(1, 12)


# def num(i, n):
#     if i < 1:
#         return
#     print(i, end=" ")
#     num(i - 1, n)
#     # if n < 1:
#     #     return
#     # print(n, end=" ")
#     # num(n - 1)
# num(10, 10)

# Reverse a array/list:
# method 1
# def reverse(f, l):
#     if f == l:
#         return
#     num[l],num[f] = num[f],num[l]
#     reverse(f + 1, l - 1)


# num = [1, 2, 3, 4, 5, 6, 7]
# reverse(0, 6)
# print(num)


# method 2
# def reverse1(i):
#     if i >= n // 2:
#         return
#     num_list[i], num_list[n - i - 1] = num_list[n - i - 1], num_list[i]
#     reverse1(i + 1)


# n = int(input("Enter the number of integer in a list :"))
# num_list = []
# for i in range(n):
#     num = int(input(f"Enter the element {i} of the list :"))
#     num_list.append(num)

# reverse1(0)
# print(num_list)


# Check Palindrome:
def reverse2(i):
    if i >= n // 2:
        return True
    if string[i] != string[n - i - 1]:
        return False
    return reverse2(i + 1)


string = "IgrhavevahrgI"
n = len(string)

if reverse2(0):
    print("Palindrome")
else:
    print("Not palindrome")
