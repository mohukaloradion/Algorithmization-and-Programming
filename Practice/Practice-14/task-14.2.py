class Node:
    def __init__(self, value) -> None:
        self.value = value
        self.next: Node | None = None


class SinglyLinkedList:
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

    def to_list(self) -> list:
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result

    def __str__(self) -> str:
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        parts.append("None")
        return " -> ".join(parts)

    def __len__(self) -> int:
        return self._size


if __name__ == "__main__":
    sll = SinglyLinkedList()
    sll.append(1)
    sll.append(2)
    sll.append(3)
    print(sll.to_list())
    print(sll)
    print(len(sll))
    print(sll.pop())
    print(sll)
    print(len(sll))