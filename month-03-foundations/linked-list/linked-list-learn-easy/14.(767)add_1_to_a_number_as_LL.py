# Definition of singly linked list:
# TC : O(n)
# SC : O(n)


class ListNode:
    def __init__(self, data=0, next=None):
        self.data = data
        self.next = next


class Solution:
    def addCarry(self, head: Optional[ListNode]) -> int:
        if head is None:
            return 1

        carry = self.addCarry(head.next)

        current_sum = head.data + carry
        head.data = current_sum % 10

        return current_sum // 10

    def addOne(self, head):

        carry = self.addCarry(head)

        if carry > 0:
            newNode = ListNode(val=carry)
            newNode.next = head
            head = newNode
            return head
        return head


class Solution_:
    def reverseLL(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        current = head
        prev = None
        while current:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
        return prev

    def addOne(self, head):

        carry = 1
        temp = self.reverseLL(head)
        current = temp
        prev = None

        while current and carry:
            current_sum = current.data + carry
            current.data = current_sum % 10
            carry = current_sum // 10
            prev = current
            current = current.next
        head = self.reverseLL(temp)

        if carry > 0:
            newNode = ListNode(val=carry)
            newNode.next = head
            head = newNode
        return head



"""
Striver Code :  

from __future__ import annotations
from typing import List, Optional


class Node:
    def __init__(self, value: int, next_node: Optional['Node'] = None) -> None:
        self.data = value
        self.next = next_node


class Solution:
    # Reverse a singly linked list and return the new head.
    def reverseList(self, head: Optional[Node]) -> Optional[Node]:
        # Previous pointer starts as null before reversal begins.
        prev: Optional[Node] = None

        # Current pointer scans the original chain.
        current = head

        # Run one traversal and flip every next pointer.
        while current is not None:
            # Store the next node before pointer redirection.
            front = current.next

            # Reverse the current link.
            current.next = prev

            # Shift both pointers forward.
            prev = current
            current = front

        # Previous pointer becomes the new head.
        return prev

    # Add one to the linked-list number by reversing twice.
    def addOne(self, head: Optional[Node]) -> Optional[Node]:
        # Reverse the list so addition starts from the 
        # least significant digit.
        head = self.reverseList(head)

        # Carry starts as one because the task adds one.
        carry = 1

        # Current pointer walks through the reversed list.
        current = head

        # Previous pointer helps in tail extension after traversal end.
        prev: Optional[Node] = None

        # Continue while nodes remain and carry still needs propagation.
        while current is not None and carry > 0:
            # Add carry to the current digit.
            current_sum = current.data + carry

            # Store the updated digit.
            current.data = current_sum % 10

            # Move carry to the next position.
            carry = current_sum // 10

            # Move traversal pointers forward.
            prev = current
            current = current.next

        # Attach one extra node when carry remains after the last node.
        if carry > 0:
            prev.next = Node(carry)

        # Reverse again to restore the original digit order.
        head = self.reverseList(head)

        # Return the updated head.
        return head


# Build a linked list from an array of digits.
def build_list(values: List[int]) -> Optional[Node]:
    dummy = Node(0)
    tail = dummy

    for value in values:
        tail.next = Node(value)
        tail = tail.next

    return dummy.next


# Print the linked list in one line.
def print_list(head: Optional[Node]) -> None:
    result: List[str] = []

    while head is not None:
        result.append(str(head.data))
        head = head.next

    print(" ".join(result))


# Run the reverse-based solution on a hard-coded sample.
def main() -> None:
    digits = [1, 5, 9]
    head = build_list(digits)

    solution = Solution()
    answer = solution.addOne(head)

    print_list(answer)


if __name__ == "__main__":
    main()
"""