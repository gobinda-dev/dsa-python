# Definition for singly-linked list.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    # TC : O(n+n/2) ->O(n)
    # SC : O(1)
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:

        if not head or head.next is None:
            head = None
            return head

        current = head
        cnt = 0

        while current:
            cnt += 1
            current = current.next

        indx = cnt // 2

        temp = head
        prev = None

        for _ in range(indx):
            prev = temp
            temp = temp.next
        prev.next = temp.next

        return head

    # TC : O(n)
    # SC : O(1)
    
    def deleteMiddle_(self, head: ListNode | None) -> ListNode | None:

        if not head or not head.next:
            return None

        slow = fast = head
        prev = None

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        prev.next = slow.next

        return head
