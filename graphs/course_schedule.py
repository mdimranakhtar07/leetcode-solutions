"""
Course Schedule
---------------
Detect cycle in directed graph. Use DFS with 3-color marking (unvisited/visiting/done).
"""


def can_finish(num_courses: int, prereqs: list[list[int]]) -> bool:
    graph = [[] for _ in range(num_courses)]
    for a, b in prereqs:
        graph[b].append(a)
    WHITE, GRAY, BLACK = 0, 1, 2
    state = [WHITE] * num_courses

    def dfs(u):
        state[u] = GRAY
        for v in graph[u]:
            if state[v] == GRAY:
                return False
            if state[v] == WHITE and not dfs(v):
                return False
        state[u] = BLACK
        return True

    for i in range(num_courses):
        if state[i] == WHITE and not dfs(i):
            return False
    return True


if __name__ == "__main__":
    assert can_finish(2, [[1, 0]]) is True
    assert can_finish(2, [[1, 0], [0, 1]]) is False
    print("ok")
