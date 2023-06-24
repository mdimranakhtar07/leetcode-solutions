"""
Group Anagrams
--------------
Key each string by its sorted letters (or by char-count tuple). Bucket into groups.
"""
from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups = defaultdict(list)
    for s in strs:
        key = "".join(sorted(s))
        groups[key].append(s)
    return list(groups.values())


if __name__ == "__main__":
    out = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert sorted(map(sorted, out)) == sorted([["eat", "tea", "ate"], ["tan", "nat"], ["bat"]])
    print("ok")
