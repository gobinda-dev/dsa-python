class Node:
    def __init__(self, data):
        # Initialize the newnode with data ,previous and next pointer.
        self.data = data
        self.next = None
        self.prev = None

    def traversal(self, head):

        current = head

        while current:
            print(current.data, end="<->")
            current = current.next

    def insetionFront(self, data, head):
        newNode = Node(data)
        newNode.next = head

        if head:
            head.prev = newNode
            head = newNode
        return head

    def insert_after_given_node(self, data, node):

        # newNode = Node(data)
        # nxtptr = node.next

        # node.next = newNode
        # newNode.prev = node
        # newNode.next = nxtptr

        # if nxtptr:
        #     nxtptr.prev = newNode

        newNode = Node(data)
        newNode.next = node.next
        newNode.prev = node

        if node.next:
            node.next.prev = newNode

        node.next = newNode

    def insert_before_given_node(self, data, node):

        newNode = Node(data)

        newNode.next = node
        newNode.prev = node.prev

        if node.prev:
            node.prev.next = newNode

        node.prev = newNode

    def insert_at_the_end(self, data, head):
        newNode = Node(data)
        if not head:
            return newNode

        current = head

        while current.next:
            current = current.next
        current.next = newNode
        newNode.prev = current
        return head

    def deletion_at_beginning(self, head):
        # current = head

        if head is None:
            print("Deletion not possible.")
            return None
        if head.next is None:
            return None

        new_head = head.next
        new_head.prev = None
        del head
        return new_head

    def deletion_at_given_position(self, head, position):

        if head is None:
            print("Double linked list is empty")
            return head

        if position < 0:
            print("Invalid position")
            return head

        if position == 0:
            if head.next:
                head.next.prev = None
            return head.next

        current = head
        count = 0

        while current and count < position:
            current = current.next
            count += 1

        if current.prev:
            current.prev.next = current.next

        if current.next:
            current.next.prev = current.prev

        del current

        return head

    def deletion_at_the_end(self, head):

        if not head or not head.next:
            return None

        current = head

        while current.next:
            current = current.next

        current.prev.next = None

        del current
        return head
