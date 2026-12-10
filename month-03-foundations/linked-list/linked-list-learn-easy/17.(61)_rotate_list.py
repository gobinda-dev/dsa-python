# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


# Circular Ring Approach
# TC : O(n)
# SC : O(1)
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        # join the last node to the first node while knowing the original head node .
        # after this go from the original head to the n-k node and point the n-k node next to none and then return the next of the n-k node.

        if not head or not head.next:
            return head

        length = 0
        current = head

        prev = None
        while current:
            length += 1
            prev = current
            current = current.next
        prev.next = head

        temp = head
        k = k % length

        prev = None

        for _ in range(length - k):
            prev = temp
            temp = temp.next

        prev.next = None
        return temp


# Slow and fast pointer Approach


class Solution_:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        # join the last node to the first node while knowing the original head node .
        # after this go from the original head to the n-k node and point the n-k node next to none and then return the next of the n-k node.

        if not head or not head.next:
            return head

        length = 1
        current = head

        while current.next:
            length += 1
            current = current.next

        k = k % length
        if k == 0:
            return head

        slow = head
        fast = head

        for _ in range(k):
            fast = fast.next

        while fast.next:
            fast = fast.next
            slow = slow.next

        fast.next = head

        new_head = slow.next
        slow.next = None

        return new_head
