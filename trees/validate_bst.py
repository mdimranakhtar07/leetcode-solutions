"""
Validate Binary Search Tree
---------------------------
DFS with (lo, hi) bounds. Each node must lie strictly in (lo, hi).
"""
from _node import TreeNode


def is_valid_bst(root: TreeNode | None) -> bool:
    def go(node, lo, hi):
        if not node:
            return True
        if node.val <= lo or node.val >= hi:
            return False
        return go(node.left, lo, node.val) and go(node.right, node.val, hi)

    return go(root, float("-inf"), float("inf"))
