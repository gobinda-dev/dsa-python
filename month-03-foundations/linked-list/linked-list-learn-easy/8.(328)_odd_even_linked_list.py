# Before modifying any next pointer, save the reference needed to continue traversing the original list.



# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    # TC : O(n)
    # SC : O(n)
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:

        if head is None or head.next is None or head.next.next is None:
            return head

        odd = []
        even = []

        i = 1
        current = head

        while current:
            if i == 1:
                i += 1
                current = current.next
                continue
            elif i % 2 == 1:
                odd.append(current)
            else:
                even.append(current)

            i += 1
            current = current.next

        n, m = len(odd), len(even)

        temp = head

        for i in range(n):
            temp.next = odd[i]
            temp = temp.next

        for j in range(m):
            temp.next = even[j]
            temp = temp.next
        temp.next = None

        return head
