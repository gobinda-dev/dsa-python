list_ = [4, 3, 5, 6, 1, 3, 7, 8]


def quick_sort(arr_, low, high):
    if low < high:
        partition = f_index(arr_, low, high)  # calls the partition function
        # Its choose  pivot ,place pivot correctly
        # return pivot's final index

        quick_sort(arr_, low, partition - 1)
        quick_sort(arr_, partition + 1, high)
    return list_


def f_index(arr_, low, high):
    pivot_ = arr_[low]
    i = low
    j = high
    while i < j:  # continues until pointers cross
        while (
            i <= high - 1 and arr_[i] <= pivot_
        ):  # move i right and point to the element that is greater than the pivot
            i += 1

        while (
            j >= low + 1 and arr_[j] > pivot_
        ):  # move j left and point to the element that is less than the pivot
            j -= 1

        if (
            i < j
        ):  # check and swap the position i and j if they haven't crossed each other
            # ie. Swap the elements that is larger than the pivot and smaller than the pivot
            # so that smaller element are placed left and larger are placed right
            arr_[i], arr_[j] = arr_[j], arr_[i]

    arr_[low], arr_[j] = arr_[j], arr_[low]
    # Swap pivot with the j  When i and j cross each other
    return j


print(quick_sort(list_, 0, 7))


# i searches for a wrong element on the left.
# j searches for a wrong element on the right.
# When both are found, swap them.
# When pointers cross, place the pivot between the two groups.
# Then recursively repeat the same process on the left and right halves.


# Time Complexity: O(nlog(n))
# Space Complexity : O(1)
