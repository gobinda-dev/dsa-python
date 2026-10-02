# TC : O(n1+n2)
# SC : O(n1+n2)

nums1 = [2, 3, 6, 8, 10]
nums2 = [0, 2, 4, 7, 9]


def merge_sorted_arr(nums1, nums2):
    temp = []
    n1 = len(nums1)
    n2 = len(nums2)
    print(n1 + n2)
    left = 0
    right = 0
    cnt = 0

    while left < n1 and right < n2:
        cnt += 1
        if nums1[left] < nums2[right]:
            temp.append(nums1[left])
            left += 1

        else:
            temp.append(nums2[right])
            right += 1
    while left < n1:
        cnt += 1
        temp.append(nums1[left])
        left += 1

    while right < n2:
        cnt += 1
        temp.append(nums2[right])
        right += 1

    print(cnt)

    return temp


print(merge_sorted_arr(nums1, nums2))
