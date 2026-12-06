"""
Following is the structure of the Node class already defined.

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

"""


# TC : O(2*n)
# SC : O(1)


def sortList(head):
    # Write your code here
    if not head or not head.next:
        return head

    cnt_0 = 0
    cnt_1 = 0
    cnt_2 = 0
    current = head

    while current:
        curr_val = current.data

        if curr_val == 0:
            cnt_0 += 1
        elif curr_val == 1:
            cnt_1 += 1
        else:
            cnt_2 += 1
        current = current.next

    temp = head
    for _ in range(cnt_0):
        temp.data = 0
        temp = temp.next
    for _ in range(cnt_1):
        temp.data = 1
        temp = temp.next
    for _ in range(cnt_2):
        temp.data = 2
        temp = temp.next

    return head


# Optimized code(Three segregation )


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def sortList_(head):
    # Write your code here
    if not head or not head.next:
        return head

    zero_head = zero_tail = Node(-1)
    ones_head = ones_tail = Node(-1)
    twos_head = twos_tail = Node(-1)

    current = head

    while current:
        nxt = current.next
        current.next = None

        if current.data == 0:
            zero_tail.next = current
            zero_tail = current

        elif current.data == 1:
            ones_tail.next = current
            ones_tail = current

        else:
            twos_tail.next = current
            twos_tail = current
        current = nxt

    zero_tail.next = ones_head.next if ones_head.next else twos_head.next
    ones_tail.next = twos_head.next

    return zero_head.next
