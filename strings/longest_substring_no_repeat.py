"""
Longest Substring Without Repeating Characters
----------------------------------------------
Sliding window. Expand right, shrink left when a char repeats.
O(n) time.
"""


def length_of_longest_substring(s: str) -> int:
    seen = {}
    l = 0
    best = 0
    for r, c in enumerate(s):
        if c in seen and seen[c] >= l:
            l = seen[c] + 1
        seen[c] = r
        best = max(best, r - l + 1)
    return best


if __name__ == "__main__":
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    print("ok")
