# TC : O(1)
# SC : O(1)

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        if not head:
            return None

        current = head
        cnt = 0
        while current:
            cnt += 1
            current = current.next
        index = cnt // 2

        curr = head
        for _ in range(index):
            curr = curr.next
        return curr


# Can you write this in a single pass


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        if not head:
            return -1

        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
