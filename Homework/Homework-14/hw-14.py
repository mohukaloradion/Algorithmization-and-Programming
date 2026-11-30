class Node:
    def __init__(self, value) -> None:
        self.value = value
        self.next: Node | None = None


class LinkedList:
    def __init__(self) -> None:
        self.head: Node | None = None
        self._size: int = 0

    def append(self, value) -> None:
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self._size += 1

    def prepend(self, value) -> None:
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        self._size += 1

    def pop_first(self):
        if self.head is None:
            raise IndexError("pop_first from empty list")
        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def pop(self):
        if self.head is None:
            raise IndexError("pop from empty list")

        if self.head.next is None:
            value = self.head.value
            self.head = None
            self._size -= 1
            return value

        current = self.head
        while current.next.next is not None:
            current = current.next

        value = current.next.value
        current.next = None
        self._size -= 1
        return value

    def __str__(self) -> str:
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        parts.append("None")
        return "Linked List: " + " -> ".join(parts)

    def __len__(self) -> int:
        return self._size


if __name__ == "__main__":
    linked_list = LinkedList()
    linked_list.append(10)
    linked_list.append(20)
    linked_list.pop_first()
    linked_list.prepend(5)
    linked_list.append(30)
    linked_list.pop()
    linked_list.append(40)

    print(linked_list)
    assert str(linked_list) == "Linked List: 5 -> 20 -> 40 -> None"