arr = [25, 46, 23, 49, 24]  # -> n
students = 4
m = students

# Brute Solution(Linear Search)
# TC : O((sum-max)*n)
# SC : O(1)


def findpages_count(arr, m):

    for pages in range(max(arr), sum(arr) + 1):
        countstudent = count(arr, pages)
        if countstudent == m:
            return pages
    return -1


def count(arr, pages):
    stud = 1
    pagescount = 0

    for x in arr:
        if (pagescount + x) <= pages:
            pagescount += x
        else:
            stud += 1
            pagescount = x
    return stud


print(findpages_count(arr, 4))


# Optimized Solution(Binary Search)
# TC :


def findPages(arr: [int], m: int) -> int:

    # Write your code here
    if len(arr) < m:
        return -1
    elif len(arr) == m:
        return max(arr)

    low = max(arr)
    high = sum(arr)

    while low <= high:
        mid = (low + high) // 2
        student_count = countStudent(arr, mid)

        if student_count <= m:
            high = mid - 1
        else:
            low = mid + 1
    pass
    return low

    # Return the minimum number of pages


def countStudent(arr, pages):
    cnt = 1
    stu_pages = 0

    for x in arr:
        if (stu_pages + x) <= pages:
            stu_pages += x
        else:
            cnt += 1
            stu_pages = x
    return cnt


print(findPages(arr, 4))
