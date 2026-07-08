list_ = [23, 34, 23, 124, 121, 22, 56, 11, 0]


def selection_sort(list_):
    n = len(list_)
    for i in range(0, n - 1):  # till second last index
        # Selecting the current position to swap with the minimum:
        # set current index as the minimum
        min_ = i
        for j in range(i + 1, n):
            # Comparing from the second element till last element
            if list_[j] < list_[min_]:
                # As soon as we get the minimum index ,set the  mininmum index to that index:
                min_ = j

        # swapping the minimum with the current position
        list_[i], list_[min_] = list_[min_], list_[i]
    return list_


selection_sort(list_)


#     n = int(input("Enter the number of element in a list:"))
#     num_list = []
#     for i in range(n):
#         num = int(input())
#         num_list.append(num)
# def bubble_sort(num_list):
# n = len(num_list)
#     didSwap = 0
#     for i in range(n - 1, 0, -1):
#         for j in range(0, i):
#             if num_list[j] > num_list[j + 1]:
#                 num_list[j + 1], num_list[j] = num_list[j], num_list[j + 1]
#                 didSwap = 1
#     if didSwap == 1:
#         return num_list


# print(bubble_sort())


def bubble_sort(list_):
    n = len(list_)
    for i in range(n - 1, 0, -1):
        for j in range(0, i):
            if list_[j] > list_[j + 1]:
                # swap
                list_[j], list_[j + 1] = list_[j + 1], list_[j]
    return list_


# Description of Insertion Sort
"""
Time complexity of Insertion sort:
 for the best case: O(n) and 
 for the worst case and worst case: O(n^2)

Space complexity of Insertion sort: O(1) for all cases

.  Why the Time Complexity of Insertion sort for best case is O(n)?
-> Because when the array is already  sorted like [1,2,3,4,5,7] then
   for each element  the while loop condition ie arr[j]> key become 
   False imediately so only the outer loop runs for the n-1 times 
   due to which TC is O(n)

This is why Insertion Sort  is used inside the TimSort for the small/nearly sorted array
Python's sorted() also uses similar property

   





"""


def insertion_sort(list_):
    n = len(list_)
    for i in range(n):
        j = i
        while j > 0 and list_[j - 1] > list_[j]:
            # swap
            list_[j - 1], list_[j] = list_[j], list_[j - 1]
            j -= 1

    return list_


print(insertion_sort(list_))
