# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        if not head:
            return head

        current = head  # current node
        count = 0
        while current:
            count += 1
            current = current.next  # move to next node
        index = (
            count - n
        )  # count the index of the node to be deleted from the beginning

        if index == 0:  # If node to be deleted is first then
            head = head.next
            return head
        # for i>0
        i = 1
        current = head.next  # Start from the second node
        #  just move the traverse space so that prev is defined
        prev = head  # Prev is the first node

        while current:
            if (
                i == index
            ):  # if the current index match with the node at index to be deleted
                prev.next = current.next
            else:
                prev = current

            i += 1  # move the index to next node
            current = current.next  # move to next node

        return head
