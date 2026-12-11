# two-pass approach
# TC : O(n)
# SC : O(n)

# Definition for a Node.
class Node:
    def __init__(self, x: int, next: "Node" = None, random: "Node" = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":

        if not head:
            return head

        old_to_new = {None: None}

        current = head

        while current:
            old_to_new[current] = Node(current.val)
            current = current.next

        current = head

        while current:
            copy = old_to_new[current]
            copy.next = old_to_new[current.next]
            copy.random = old_to_new[current.random]

            current = current.next

        return old_to_new[head]



    # TC : O(n)
    # SC : O(1)
    def copyRandomList_optimal(self, head: "Optional[Node]") -> "Optional[Node]":

        if not head:
            return head

        current = head

        # Insert the copied Nodes

        while current:
            newNode = Node(current.val)
            newNode.next = current.next
            current.next = newNode
            current = newNode.next

        current = head

        # Assign the random pointers

        while current:
            current.next.random = current.random.next if current.random else None
            current = current.next.next

        current = head

        copy_head = head.next

        while current:
            copy = current.next
            current.next = copy.next

            if copy.next:
                copy.next = copy.next.next

            current = current.next

        return copy_head
