# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:

        if not head or not head.next:
            return head

        length = 0
        current = head
        while current:
            length += 1
            current = current.next

        num_gr = length // k

        temp = head

        prev_node = None
        first_node = temp
        prev = None

        while temp and num_gr:
            first_node = temp
            prev = None

            for _ in range(k):
                nextNode = temp.next
                temp.next = prev
                prev = temp
                temp = nextNode
            num_gr -= 1

            # Node to connect like 1 to 4

            if prev_node:
                prev_node.next = prev
                prev_node = first_node

            else:
                prev_node = first_node
                head_ = prev

        first_node.next = temp

        return head_

    # Cleaner version

    def reverseKGroup_(self, head: ListNode | None, k: int) -> ListNode | None:

        if not head or k == 1:
            return head

        length = 0
        current = head

        while current:
            length += 1
            current = current.next

        groups = length // k

        dummy = ListNode(0)
        dummy.next = head
        current = head

        group_prev = dummy

        for _ in range(groups):
            group_start = current
            prev = None

            for _ in range(k):
                nxt = current.next
                current.next = prev
                prev = current
                current = nxt

            group_prev.next = prev
            group_start.next = current

            group_prev = group_start

        return dummy.next


"""

Pointer          	What it points to after reversal	   Purpose
group_prev	        - Tail of the previous group	       Connects the previous group to the new head (prev) of the current group.
group_start	        - Tail of the current group	           Connects the new tail of the current group to the next unreversed node (current).

"""


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution_:
    def reverseKGroup_kth(self, head: ListNode | None, k: int) -> ListNode | None:

        if not head or k == 1:
            return head

        dummy = ListNode(0)
        dummy.next = head

        group_prev = dummy

        while True:
            kth = group_prev

            for _ in range(k):
                kth = kth.next

                if not kth:
                    return dummy.next

            group_next = kth.next

            prev = group_next
            current = group_prev.next

            while current != group_next:
                nxt = current.next
                current.next = prev
                prev = current
                current = nxt

            old_group_start = group_prev.next
            group_prev.next = kth
            group_prev = old_group_start

        return dummy.next
