# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        def sortLL(head):
            if not head or not head.next:
                return head

            mid_node = find_middle(head)

            left_head = head
            right_head = mid_node.next

            mid_node.next = None

            left = sortLL(left_head)
            right = sortLL(right_head)

            return mergeTwoLists(left, right)

        def find_middle(head):

            slow = head
            fast = head.next

            while fast and fast.next:
                fast = fast.next.next
                slow = slow.next

            return slow

        def mergeTwoLists(list1, list2):
            dummy = ListNode(-1, None)
            temp = dummy

            while list1 and list2:
                if list1.val < list2.val:
                    temp.next = list1
                    temp = list1
                    list1 = list1.next

                else:
                    temp.next = list2
                    temp = list2
                    list2 = list2.next
            if list1:
                temp.next = list1

            else:
                temp.next = list2

            return dummy.next

        return sortLL(head)
