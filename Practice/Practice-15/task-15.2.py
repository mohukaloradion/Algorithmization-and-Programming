from collections import deque


class TreeNode:
    def __init__(self, key: int) -> None:
        self.key = key
        self.left: TreeNode | None = None
        self.right: TreeNode | None = None


class BinarySearchTree:
    def __init__(self) -> None:
        self.root: TreeNode | None = None

    def insert(self, key: int) -> None:
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node: TreeNode | None, key: int) -> TreeNode:
        if node is None:
            return TreeNode(key)
        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)
        return node

    def level_order(self) -> list[int]:
        if self.root is None:
            return []
        result: list[int] = []
        queue: deque[TreeNode] = deque([self.root])
        while queue:
            current = queue.popleft()
            result.append(current.key)
            if current.left is not None:
                queue.append(current.left)
            if current.right is not None:
                queue.append(current.right)
        return result

    def height(self) -> int:
        return self._height_recursive(self.root)

    def _height_recursive(self, node: TreeNode | None) -> int:
        if node is None:
            return -1
        return 1 + max(
            self._height_recursive(node.left),
            self._height_recursive(node.right),
        )


if __name__ == "__main__":
    bst = BinarySearchTree()
    for val in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(val)

    print(bst.level_order())
    print(bst.height())