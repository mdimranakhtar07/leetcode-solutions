"""
Invert Binary Tree
------------------
Swap left and right recursively.
"""
from _node import TreeNode


def invert(root: TreeNode | None) -> TreeNode | None:
    if not root:
        return None
    root.left, root.right = invert(root.right), invert(root.left)
    return root
