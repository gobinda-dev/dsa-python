def merge_sort(arr_list, low, high):
    if low >= high:
        return
    mid = (low + high) // 2

    merge_sort(arr_list, low, mid)
    merge_sort(arr_list, mid + 1, high)
    merge(arr_list, low, mid, high)


def merge(arr_list, low, mid, high):
    temp = []
    left = low
    right = mid + 1
    while left <= mid and right <= high:
        if arr_list[left] <= arr_list[right]:
            temp.append(arr_list[left])
            left += 1
        else:
            temp.append(arr_list[right])
            right += 1

    while left <= mid:
        temp.append(arr_list[left])
        left += 1
    while right <= high:
        temp.append(arr_list[right])
        right += 1

    for i in range(low, high + 1):
        arr_list[i] = temp[i - low]
    return arr_list

list_ = [2, 4, 3, 2, 34, 4, 23, 5, 6]
n = len(list_)
merge_sort(list_, 0, 8)
print(list_)
