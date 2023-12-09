"""
Word Break
----------
dp[i] = True if s[:i] can be segmented. dp[i] = any(dp[j] and s[j:i] in words).
"""


def word_break(s: str, word_dict: list[str]) -> bool:
    words = set(word_dict)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[-1]


if __name__ == "__main__":
    assert word_break("leetcode", ["leet", "code"]) is True
    print("ok")
