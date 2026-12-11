class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class MyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1

        current = self.head
        for _ in range(index):
            current = current.next
        return current.data

    def addAtHead(self, val: int) -> None:
        self.addAtIndex(0, val)

    def addAtTail(self, val: int) -> None:
        self.addAtIndex(self.size, val)

    def addAtIndex(self, index: int, val: int) -> None:
        if index > self.size:
            return
        if index < 0:
            index = 0

        newNode = Node(val)

        if index == 0:
            newNode.next = self.head
            if self.head:
                self.head.prev = newNode
            self.size += 1
            self.head = newNode
            return
        else:
            current = self.head
            count = 1
            while current and count < index:
                current = current.next
                count += 1

            newNode.next = current.next
            newNode.prev = current
            if current.next:
                current.next.prev = newNode
            current.next = newNode

        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return
        if not self.head:
            return

        if index == 0:
            if not self.head.next:
                self.size -= 1
                self.head = None
                return

            self.head = self.head.next
            self.head.prev = None
        else:
            current = self.head
            count = 0
            while current and count < index:
                current = current.next
                count += 1

            if current.next:
                current.next.prev = current.prev

            if current.prev:
                current.prev.next = current.next

        self.size -= 1


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)
