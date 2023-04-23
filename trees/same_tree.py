"""
Same Tree
---------
Two trees are same if roots match and subtrees match.
"""
from _node import TreeNode


def is_same(p: TreeNode | None, q: TreeNode | None) -> bool:
    if not p and not q:
        return True
    if not p or not q:
        return False
    return p.val == q.val and is_same(p.left, q.left) and is_same(p.right, q.right)
