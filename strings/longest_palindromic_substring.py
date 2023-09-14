"""
Longest Palindromic Substring
-----------------------------
Expand-around-center approach. Try every index as a center (odd and even lengths).
O(n^2) time, O(1) space.
"""


def longest_palindrome(s: str) -> str:
    if not s:
        return ""

    def expand(l: int, r: int) -> str:
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1
            r += 1
        return s[l + 1 : r]

    best = ""
    for i in range(len(s)):
        a = expand(i, i)
        b = expand(i, i + 1)
        for cand in (a, b):
            if len(cand) > len(best):
                best = cand
    return best


if __name__ == "__main__":
    assert longest_palindrome("babad") in ("bab", "aba")
    print("ok")
