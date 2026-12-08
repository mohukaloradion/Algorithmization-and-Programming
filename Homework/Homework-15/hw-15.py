class TreeNode:
    def __init__(self, val: int) -> None:
        self.val = val
        self.left: TreeNode | None = None
        self.right: TreeNode | None = None


def is_valid_bst(
    root: TreeNode | None,
    min_val: float = float("-inf"),
    max_val: float = float("inf"),
) -> bool:
    if root is None:
        return True
    if not (min_val < root.val < max_val):
        return False
    return is_valid_bst(root.left, min_val, root.val) and is_valid_bst(
        root.right, root.val, max_val
    )


if __name__ == "__main__":
    tree_root = TreeNode(10)
    tree_root.left = TreeNode(5)
    tree_root.right = TreeNode(15)

    result = is_valid_bst(tree_root)
    print(f"Чи є дерево коректним BST: {result}")