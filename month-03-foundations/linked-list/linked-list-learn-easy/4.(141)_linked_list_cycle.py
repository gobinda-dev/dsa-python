# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None


# TC : O(n)
# SC : O(n)


# Dictionary used
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        visited = {}

        current = head

        while current:
            if current in visited:
                return True
            visited[current] = current.val
            current = current.next
        return False


# Set Used
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        visited = set()

        current = head

        while current:
            if current in visited:
                return True

            visited.add(current)
            current = current.next

        return False


# TC : O(n)
# SC : O(1)
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head

        # Ensure fast and fast.next are not None before jumping 2 steps
        while fast and fast.next:
            slow = slow.next  # Move 1 step
            fast = fast.next.next  # Move 2 steps

            if slow == fast:  # Pointers met inside a cycle
                return True

        return False  # Fast reached the end (no cycle)
