"""
Longest Increasing Subsequence
------------------------------
O(n log n) with patience sorting (binary search).
"""
from bisect import bisect_left


def length_of_lis(nums: list[int]) -> int:
    tails = []
    for n in nums:
        i = bisect_left(tails, n)
        if i == len(tails):
            tails.append(n)
        else:
            tails[i] = n
    return len(tails)


if __name__ == "__main__":
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    print("ok")
