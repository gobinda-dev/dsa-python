# Definition for singly-linked list.


# TC : O(n+n/2)
# SC : O(n)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    # TC : O(n+n/2)
    # SC : O(n)
    
    def isPalindrome(self, head: ListNode | None) -> bool:
        node = []

        current = head

        cnt = 0
        while current:
            node.append(current.val)
            cnt += 1
            current = current.next
        mid = cnt // 2
        if cnt % 2 == 1:
            left = mid - 1
            right = mid + 1
        else:
            right = mid
            left = mid - 1

        while left >= 0 and right < cnt:
            if node[left] != node[right]:
                return False
            left -= 1
            right += 1
        return True

    # Optimized code

    # TC : O(n)
    # SC : O(1)

    def isPalindrome_Optimized(self, head: ListNode | None) -> bool:

        # Finding middle of the linked list
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Reverse the second half

        current = slow
        prev = None

        while current:
            nextnode = current.next
            current.next = prev
            prev = current
            current = nextnode

        # Compare both halves
        left = head
        right = prev

        while right:
            if left.val != right.val:
                return False
            left = left.next
            right = right.next

        return True
