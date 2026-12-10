from collections import deque


class Solution:
    def flatten(self, head: "Node | None") -> "Node | None":
        if not head:
            return None

        cur = head
        stack = []

        while cur:
            # 1. Always check for a child, even on nodes popped from the stack
            if cur.child:
                if cur.next:
                    stack.append(cur.next)
                    cur.next.prev = None

                cur.next = cur.child
                cur.child.prev = cur
                cur.child = None

            # 2. If we hit the end of a branch and still have saved nodes, pop and attach
            if not cur.next and stack:
                nxt = stack.pop()
                cur.next = nxt
                nxt.prev = cur

            cur = cur.next

        return head

    def flatten_lc(self, head: "Optional[Node]") -> "Optional[Node]":
        if not head:
            return head

        current = head
        tail = current
        stack = deque()

        while current:
            if current.child:
                if current.next:
                    stack.append(current.next)
                    current.next.prev = None

                child = current.child
                current.next = child
                child.prev = current
                current.child = None

            tail = current
            current = current.next

        while stack:
            curr = stack.pop()
            tail.next = curr
            curr.prev = tail

            while curr:
                tail = curr
                curr = curr.next

        return head

    # Using recursion

    def flatten_recurr_dfs(self, head: "Optional[Node]") -> "Optional[Node]":
        if not head:
            return head

        def dfs(node: "Optional[Node]") -> "Optional[Node]":
            current = node
            tail = node
            while current:
                nxt = current.next
                if current.child:
                    child_tail = dfs(current.child)

                    current.next = current.child
                    current.child.prev = current
                    current.child = None

                    if nxt:
                        child_tail.next = nxt
                        nxt.prev = child_tail
                    tail = child_tail
                else:
                    tail = current
                current = nxt

            return tail

        dfs(head)

        return head
