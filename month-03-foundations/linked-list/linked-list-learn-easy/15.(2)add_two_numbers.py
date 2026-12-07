# Definition for singly-linked list.


# TC : O(max(n1,n2))
# SC : O(max(n1,n2))


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(
        self, l1: ListNode | None, l2: ListNode | None
    ) -> ListNode | None:

        dummyNode = ListNode(0)
        temp = dummyNode
        carry = 0

        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            current_sum = val1 + val2 + carry
            carry = current_sum // 10
            digit = current_sum % 10

            temp.next = ListNode(digit)
            temp = temp.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return dummyNode.next
