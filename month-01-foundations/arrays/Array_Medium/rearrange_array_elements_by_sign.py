# Rearranging Array Elements by sign ie in an alternating order by sign
# Brute Solution
# TC : O(2n)
# SC : O(n)

nums = [2, 3, 4, -1, -2, 3, -5, -9]


def rearr_array(nums):
    n = len(nums)
    temp = [0] * n
    positive = 0
    negative = n // 2
    for i in range(n):
        if nums[i] >= 0 and positive < n / 2:
            # Positive
            temp[positive] = nums[i]
            positive += 1
        else:
            temp[negative] = nums[i]
            negative += 1

    p_index = 0
    n_index = n // 2

    for j in range(n):
        if j % 2 == 0:
            nums[j] = temp[p_index]
            p_index += 1
        else:
            nums[j] = temp[n_index]
            n_index += 1
    return nums


print(rearr_array(nums))


nums = [2, 3, 4, -1, -2, 3, -5, -9]


# Better Solution
# We are creating a temp array or list and returning this as a answer
# TC : O(n)
# SC : O(n)


def optimal_sol(nums):
    n = len(nums)
    temp_nums = [0] * n
    positive = 0
    negative = 1

    for i in range(n):
        if nums[i] < 0:
            temp_nums[negative] = nums[i]
            negative += 2
        else:
            temp_nums[positive] = nums[i]
            positive += 2
    return temp_nums


print(nums)
print(optimal_sol(nums))
