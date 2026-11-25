arr1 = [1, 3, 4, 7, 10, 12]
arr2 = [2, 3, 6, 15]

# TC : O(n + m)
# SC : O(n + m)


def findMediansortedArrays_brute(arr1, arr2):
    n1 = len(arr1)
    n2 = len(arr2)
    arr3 = []

    left = 0
    right = 0

    while left < n1 and right < n2:
        if arr1[left] <= arr2[right]:
            arr3.append(arr1[left])
            left += 1
        else:
            arr3.append(arr2[right])
            right += 1

    while left < n1:
        arr3.append(arr1[left])
        left += 1
    while right < n2:
        arr3.append(arr2[right])
        right += 1
    n = n1 + n2
    if n % 2 == 0:
        median = (arr3[n // 2 - 1] + arr3[n // 2]) / 2
    else:
        median = arr3[n // 2]
    return median


print(findMediansortedArrays_brute(arr1, arr2))


# Optimization of the Space Complexity
# TC : O(n+m)
# SC : O(1)


def findMedianSortedArrays(nums1: list[int], nums2: list[int]) -> float:
    n1 = len(nums1)
    n2 = len(nums2)
    left = 0
    right = 0
    n = len(nums1) + len(nums2)

    if n % 2 == 0:  # even length
        ind1 = n // 2
        ind2 = n // 2 - 1
    else:  # odd length
        ind1 = n // 2
        ind2 = n // 2
    cnt = 0
    while left < n1 and right < n2:
        if nums1[left] <= nums2[right]:
            if cnt == ind1:
                elem1 = nums1[left]
            if cnt == ind2:
                elem2 = nums1[left]
            cnt += 1
            left += 1

        else:
            if cnt == ind1:
                elem1 = nums2[right]
            if cnt == ind2:
                elem2 = nums2[right]
            cnt += 1
            right += 1


    while left < n1:
        if cnt == ind1:
            elem1 = nums1[left]
        if cnt == ind2:
            elem2 = nums1[left]
        cnt += 1
        left += 1

    while right < n2:
        if cnt == ind1:
            elem1 = nums2[right]
        if cnt == ind2:
            elem2 = nums2[right]
        cnt += 1
        right += 1


    median = (elem1 + elem2) / 2
    return median


print(findMedianSortedArrays([1, 3], [2]))
