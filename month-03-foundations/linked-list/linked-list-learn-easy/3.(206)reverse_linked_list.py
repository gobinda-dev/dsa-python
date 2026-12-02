# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None  # It points to the last node of the reversed Linked list  at the beginning

        current = (
            head  # it points to the first node of the linked list and move forward.
        )

        while current:
            temp = current

            if not prev:
                temp.next = None
            else:
                temp.next = prev

            prev = current
            current = current.next
        return prev


head = [1, 2, 3, 4, 5]

s = Solution
s.reverseList(self, head)
