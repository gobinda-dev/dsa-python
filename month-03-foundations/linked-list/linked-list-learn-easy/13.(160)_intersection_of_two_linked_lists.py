# Definition for singly-linked list.


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


# Cleaner code :

# TC : O(2(n+m)) -> O(n+m)
# SC : O(1)


class Solution:
    def getIntersectionNode(
        self, headA: ListNode, headB: ListNode
    ) -> Optional[ListNode]:

        lenA = lenB = 0
        a, b = headA, headB

        while a:
            lenA += 1
            a = a.next
        while b:
            lenB += 1
            b = b.next

        a, b = headA, headB

        for _ in range(abs(lenA - lenB)):
            if lenA > lenB:
                a = a.next
            else:
                b = b.next

        while a is not b:
            a = a.next
            b = b.next

        return a


# Two-pointer switching (more elegant)# Definition for singly-linked list.


# TC : O(n+m)
# SC : O(1)
class Solution_:
    def getIntersectionNode(
        self, headA: ListNode, headB: ListNode
    ) -> Optional[ListNode]:

        a, b = headA, headB

        while a is not b:
            a = a.next if a else headB
            b = b.next if b else headA
        return a
