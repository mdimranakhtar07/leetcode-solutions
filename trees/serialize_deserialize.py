"""
Serialize and Deserialize Binary Tree
-------------------------------------
Preorder traversal with sentinel for nulls.
"""
from _node import TreeNode


def serialize(root: TreeNode | None) -> str:
    parts = []

    def go(n):
        if not n:
            parts.append("#")
            return
        parts.append(str(n.val))
        go(n.left)
        go(n.right)

    go(root)
    return ",".join(parts)


def deserialize(data: str) -> TreeNode | None:
    it = iter(data.split(","))

    def go():
        v = next(it)
        if v == "#":
            return None
        node = TreeNode(int(v))
        node.left = go()
        node.right = go()
        return node

    return go()
