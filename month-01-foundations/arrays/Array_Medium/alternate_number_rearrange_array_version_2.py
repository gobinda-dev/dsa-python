nums = [1, 1, -1, 1, -1, 2, 3, 4, -3, 1]


# TC : O(n)
# SC : O(n)
def alternate_num(nums):
    n = len(nums)
    pos_arr = []
    neg_arr = []

    for i in range(n):
        if nums[i] < 0:
            neg_arr.append(nums[i])

        else:
            pos_arr.append(nums[i])

    n1 = len(pos_arr)  # length of positive:
    n2 = len(neg_arr)  # length of negative:
    positive = 0
    negative = 0
    for j in range(n):
        if j > 2 * n1:
            nums[j] = neg_arr[negative]
            negative += 1
            continue
        elif j > 2 * n2:
            nums[j] = pos_arr[positive]
            positive += 1
            continue
        if j % 2 == 0 and positive < 2 * n1:
            nums[j] = pos_arr[positive]
            positive += 1
        elif negative < 2 * n2:
            nums[j] = neg_arr[negative]
            negative += 1
    return nums


print(nums)
print(alternate_num(nums))


# TC : O(n)
# SC : O(n)


def alternate_num_2(nums):
    n = len(nums)
    pos_arr = []
    neg_arr = []

    for i in range(n):
        if nums[i] > 0:
            pos_arr.append(nums[i])
        else:
            neg_arr.append(nums[i])
    len_neg = len(neg_arr)
    len_pos = len(pos_arr)

    if len_pos > len_neg:
        for i in range(len_neg):
            nums[2 * i] = pos_arr[i]
            nums[2 * i + 1] = neg_arr[i]
        index = len_neg * 2
        for j in range(index, n):
            nums[j] = pos_arr[len_neg]
            len_neg += 1
    else:
        for i in range(len_pos):
            nums[2 * i] = pos_arr[i]
            nums[2 * i + 1] = neg_arr[i]
        index = 2 * len_pos
        for j in range(index, n):
            nums[j] = neg_arr[len_pos]
            len_pos += 1

    return nums


print()
print(alternate_num_2(nums))
