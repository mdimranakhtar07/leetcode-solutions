"""
Maximum Depth of Binary Tree
----------------------------
Recursion: 1 + max(left, right).
"""
from _node import TreeNode


def max_depth(root: TreeNode | None) -> int:
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
