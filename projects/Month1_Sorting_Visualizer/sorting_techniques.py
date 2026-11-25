def Selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def Bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1, 0, -1):
        for j in range(i):
            if arr[j] > arr[j + 1]:
                # swap
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def Insertion_sort(arr):
    n = len(arr)
    for i in range(n):
        j = i
        while j > 0 and arr[j - 1] > arr[j]:
            # swap
            arr[j - 1], arr[j] = arr[j], arr[j - 1]
            j -= 1

    return arr


def Merge_sort(arr, low, high):
    if low >= high:
        return
    mid = (low + high) // 2

    Merge_sort(arr, low, mid)
    Merge_sort(arr, mid + 1, high)
    Merge(arr, low, mid, high)
    return arr


def Merge(arr, low, mid, high):
    temp = []
    left = low
    right = mid + 1
    while left <= mid and right <= high:
        if arr[left] <= arr[right]:
            temp.append(arr[left])
            left += 1
        else:
            temp.append(arr[right])
            right += 1

    while left <= mid:
        temp.append(arr[left])
        left += 1
    while right <= high:
        temp.append(arr[right])
        right += 1

    for i in range(low, high + 1):
        arr[i] = temp[i - low]
    return arr


def Quick_sort(arr, low, high):
    if low < high:
        partition = f_index(arr, low, high)

        Quick_sort(arr, low, partition - 1)
        Quick_sort(arr, partition + 1, high)
    return arr


def f_index(arr, low, high):
    pivot_ = arr[low]
    i = low
    j = high
    while i < j:
        while i <= high - 1 and arr[i] <= pivot_:
            i += 1

        while j >= low + 1 and arr[j] > pivot_:
            j -= 1

        if i < j:
            arr[i], arr[j] = arr[j], arr[i]

    arr[low], arr[j] = arr[j], arr[low]
    return j
