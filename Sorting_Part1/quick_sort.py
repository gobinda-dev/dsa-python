list_ = [4, 3, 5, 6, 1, 3, 7, 8]


def quick_sort(arr_, low, high):
    if low < high:
        partition = f_index(arr_, low, high)
        quick_sort(arr_, low, partition - 1)
        quick_sort(arr_, partition + 1, high)
    return list_


def f_index(arr_, low, high):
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


print(quick_sort(list_, 0, 7))
