# for harder problem
# Brute --> Better --> Optimal


# Brute solution
# first we sort the array using the sorting techniques like merge sort or quick sort
# Then we find the largest element which would be the last element of index n-1

# Timecomplexity : O(nlog(n))
# space complexity : O(n) for merge sort and O(1) for quick sort


# Optimal solution
lst_num = [86, 34, 45, 23, 23, 33, 88, 56, 78, 88]
num = len(lst_num)


def findlargest(lst_num, n):
    # Timecomplexity: O(n)
    # Spacecomplexity: O(1)
    largest = lst_num[0]
    for elem in lst_num:
        if largest < elem:
            largest = elem

    return largest


print(findlargest(lst_num, num))


# Finding the second largest element :
# numb_lst = [34, 45, 23, 22, 56, 54, 67, 66, 44]
# n = len(numb_lst)

# Brute solution
""" first sort the array[O(nlog(n))] and then search for the second largest element [O(n)] """
# Time Complexity : O(n + nlog(n))

# Better solution
""" First find the largest element and then find the second largest element in the array by looping through the array
    Time Complexity : O(2n)
    Space Complexity : O(1)
"""


def secondlargest(arr, n):
    largest = arr[0]
    for elem in arr:
        if elem > largest:
            largest = elem
    slargest = -1
    for i in range(n):
        if arr[i] > slargest and arr[i] < largest:
            slargest = arr[i]
    return slargest


print(secondlargest(lst_num, num))


# Optimal solution

"""TimeComplexity : O(n)
   SpaceComplexity : O(1)
"""


def optimized_sl(arr, n):
    largest = arr[0]
    slargest = -1
    for i in range(n):
        if arr[i] > largest:
            slargest = largest
            largest = arr[i]
        elif slargest < arr[i] and arr[i] < largest:
            slargest = arr[i]

    return largest, slargest


print(optimized_sl(lst_num, num))


def second_smallest(arr, n):
    smallest = arr[0]
    second_smallest = findlargest(lst_num, num)
    for elem in arr:
        if elem < smallest:
            second_smallest = smallest
            smallest = elem
        elif elem < second_smallest and elem != smallest:
            second_smallest = elem

    return smallest, second_smallest


print(second_smallest(lst_num, num))
