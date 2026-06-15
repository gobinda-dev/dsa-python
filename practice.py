# selection sort
number_ls = [4, 3, 6, 5, 45, 2, 0, 1]


def selection_sort(number_ls):
    n = len(number_ls)
    for i in range(n - 1):
        min_index = i
        for j in range(i, n - 1):
            if number_ls[min_index] > number_ls[j + 1]:
                min_index = j + 1

        number_ls[i], number_ls[min_index] = number_ls[min_index], number_ls[i]
    return number_ls


def bubble_sort(number_ls):
    n = len(number_ls)

    for i in range(n - 1, 0, -1):
        for j in range(0, i):
            if number_ls[j] > number_ls[j + 1]:
                number_ls[j], number_ls[j + 1] = number_ls[j + 1], number_ls[j]
    return number_ls


def insertion_sort(number_ls):
    n = len(number_ls)
    for i in range(n):
        j = i
        while number_ls[j - 1] > number_ls[j] and j > 0:
            number_ls[j - 1], number_ls[j] = number_ls[j], number_ls[j - 1]
            j -= 1


def merge_sort(number_ls, low, high):
    if low >= high:
        return
    mid = (low + high) // 2
    merge_sort(number_ls, low, mid)
    merge_sort(number_ls, mid + 1, high)
    merge(number_ls, low, mid, high)


def merge(number_ls, low, mid, high):
    temp = []
    left = low
    right = mid + 1
    while left <= mid and right <= high:
        if number_ls[left] <= number_ls[right]:
            temp.append(number_ls[left])
            left += 1
        else:
            temp.append(number_ls[right])
            right += 1
    while left <= mid:
        temp.append(number_ls[left])
        left += 1
    while right <= high:
        temp.append(number_ls[right])
        right += 1

    for i in range(low, high + 1):
        number_ls[i] = temp[i - low]


def quick_sort(number_ls, low, high):
    cnt = 0
    if low < high:
        partition = f_index(number_ls, low, high)
        quick_sort(number_ls, low, partition - 1)
        quick_sort(number_ls, partition + 1, high)

    return cnt


def f_index(number_ls, low, high):
    pivot = number_ls[low]
    i = low
    j = high
    while i < j:
        while i <= high - 1 and number_ls[i] <= pivot:
            i += 1

        while j >= low + 1 and number_ls[j] > pivot:
            j -= 1

        if i < j:
            number_ls[j], number_ls[i] = number_ls[i], number_ls[j]
    number_ls[low], number_ls[j] = number_ls[j], number_ls[low]
    return j


# arr_ = [12, 23, 11, 0, 4, 6, 34, 8, 56, 69]
# arr_ = [0, 11, 12, 23, 27, 28, 56, 57, 69]
# arr_ = [68, 57, 56, 2, 27, 23, 12, 11, 0]


def bubble_sort_implement(arr_):
    n = len(arr_)
    for i in range(n - 1, 0, -1):
        cnt = 0
        swapped = False

        for j in range(0, i):
            if arr_[j] > arr_[j + 1]:
                arr_[j], arr_[j + 1] = arr_[j + 1], arr_[j]
                swapped = True

        if not swapped:
            break
        print("Swapped Time:", cnt)

    return arr_


def selection_sort_implement(arr_):
    n = len(arr_)
    for i in range(0, n - 1):
        min_index = i
        for j in range(i + 1, n):
            if arr_[j] < arr_[min_index]:
                min_index = j
        # swapping current with the minimum value
        arr_[i], arr_[min_index] = arr_[min_index], arr_[i]
    return arr_


# print(selection_sort_implement(arr_))


# optimized bubble sort:
def bubble_sort_implement1(arr_):
    n = len(arr_)
    print("The list is :", arr_)
    for i in range(n - 1, 0, -1):
        swapped = False
        print("for i:", i)
        for j in range(0, i):
            print("At j:", j)
            if arr_[j] > arr_[j + 1]:
                print(f"Swapping occurs between :{arr_[j]} and {arr_[j + 1]}")
                arr_[j], arr_[j + 1] = arr_[j + 1], arr_[j]
                swapped = True
                print(arr_)
        if not swapped:
            break
        print()
        print()
    return arr_


arr_ = [12, 23, 11, 0, 4, 6, 34, 8, 56, 69]


def insertion_sort_(arr_):
    for i in range(1, len(arr_)):
        key = arr_[i]  # assigning value to be placed in correct order as key
        j = i - 1
        while j >= 0 and arr_[j] > key:
            arr_[j + 1] = arr_[j]  # shifting the elements to the right that are greater
            j -= 1  # than the key
        # Now the condition become false as the element that j is pointing
        # is less than the key so the key must be placed just after it
        # ie j+1 will be the correct position of the key
        arr_[j + 1] = key  # place the key in the correct position
    return arr_


def merge_sort1_(arr_, low, high):
    if low >= high:
        return
    mid = (low + high) // 2
    merge_sort(arr_, low, mid)
    merge_sort(arr_, mid + 1, high)
    merge_arr(arr_, low, mid, high)
    return arr_


def merge_arr(arr_, low, mid, high):
    temp = []
    left = low
    right = mid + 1
    while left <= mid and right <= high:
        if arr_[left] <= arr_[right]:
            temp.append(arr_[left])
            left += 1
        else:
            temp.append(arr_[right])
            right += 1
    while left <= mid:
        temp.append(arr_[left])
        left += 1

    while right <= high:
        temp.append(arr_[right])
        right += 1

    for i in range(low, high + 1):
        arr_[i] = temp[i - low]


# Time Complexity : O(nlog(n)) # since we are dividing the array n-1 times and  dividing into two so ,
# Space Complexity : O(n)  # since we are using the temporary array
def quick_sort(arr_, low, high):
    if low < high:
        partition = find_index(arr_, low, high)
        quick_sort(arr_, low, partition - 1)
        quick_sort(arr_, partition + 1, high)
    return arr_


def find_index(arr_, low, high):
    pivot_ = arr_[low]
    i = low
    j = high

    while i < j:
        while i <= high - 1 and arr_[i] <= pivot_:
            i += 1

        while j >= low + 1 and arr_[j] > pivot_:
            j -= 1

        if i < j:
            arr_[i], arr_[j] = arr_[j], arr_[i]
    arr_[low], arr_[j] = arr_[j], arr_[low]
    return j


arr = [12, 23, 11, 0, 4, 6, 34, 8, 56, 69]

print(quick_sort(arr, 0, 9))
