"""
Clone Graph
-----------
DFS with a dict mapping original -> clone to handle cycles.
"""


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors or []


def clone_graph(node: Node | None) -> Node | None:
    if not node:
        return None
    seen = {}

    def dfs(n):
        if n in seen:
            return seen[n]
        copy = Node(n.val)
        seen[n] = copy
        for nb in n.neighbors:
            copy.neighbors.append(dfs(nb))
        return copy

    return dfs(node)
