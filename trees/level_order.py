"""
Binary Tree Level Order Traversal
---------------------------------
BFS with a queue, track nodes per level.
"""
from collections import deque
from _node import TreeNode


def level_order(root: TreeNode | None) -> list[list[int]]:
    if not root:
        return []
    q = deque([root])
    out = []
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        out.append(level)
    return out
