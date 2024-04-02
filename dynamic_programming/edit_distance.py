"""
Edit Distance (Levenshtein)
---------------------------
dp[i][j] = min ops to convert word1[:i] to word2[:j].
If chars match, dp[i][j] = dp[i-1][j-1]; else 1 + min(insert, delete, replace).
"""


def min_distance(w1: str, w2: str) -> int:
    m, n = len(w1), len(w2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if w1[i - 1] == w2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[m][n]


if __name__ == "__main__":
    assert min_distance("horse", "ros") == 3
    print("ok")
