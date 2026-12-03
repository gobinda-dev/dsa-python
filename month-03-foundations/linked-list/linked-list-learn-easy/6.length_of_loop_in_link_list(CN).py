class Node:
    def __init__(self, data=0, next=None):
        self.val = data
        self.next = next


# Please do not change code above.


def lengthOfLoop(head: Node) -> int:
    # Write your code here
    if head == None:
        return 0
    pos_node = {}

    current = head
    i = 0
    while current:
        if current in pos_node:
            return i - pos_node[current]

        else:
            pos_node[current] = i

        current = current.next
        i += 1

    return 0


def lengthOfLoop_(head: Node) -> int:
    # Write your code here
    if head == None:
        return 0

    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            break
    if not fast or not fast.next:
        return 0

    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next

    # slow is pointing to the first node of the loop
    temp = slow.next
    cnt = 1

    while slow != temp:
        cnt += 1
        temp = temp.next
    return cnt
