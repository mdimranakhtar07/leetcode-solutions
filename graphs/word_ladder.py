"""
Word Ladder
-----------
BFS. Preprocess by generic patterns (e.g., h*t) to speed up neighbor lookup.
"""
from collections import defaultdict, deque


def ladder_length(begin: str, end: str, word_list: list[str]) -> int:
    if end not in word_list:
        return 0
    L = len(begin)
    patterns = defaultdict(list)
    for w in word_list:
        for i in range(L):
            patterns[w[:i] + "*" + w[i + 1 :]].append(w)

    q = deque([(begin, 1)])
    seen = {begin}
    while q:
        word, steps = q.popleft()
        for i in range(L):
            key = word[:i] + "*" + word[i + 1 :]
            for nb in patterns[key]:
                if nb == end:
                    return steps + 1
                if nb not in seen:
                    seen.add(nb)
                    q.append((nb, steps + 1))
    return 0
