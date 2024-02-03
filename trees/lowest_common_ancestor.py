"""
Lowest Common Ancestor of a Binary Tree
---------------------------------------
Recursion: if current is p or q, return current. Otherwise recurse both sides.
If both sides non-null, current is LCA.
"""
from _node import TreeNode


def lca(root: TreeNode | None, p: TreeNode, q: TreeNode) -> TreeNode | None:
    if not root or root is p or root is q:
        return root
    left = lca(root.left, p, q)
    right = lca(root.right, p, q)
    if left and right:
        return root
    return left or right
