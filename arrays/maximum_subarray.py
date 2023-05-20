"""
Maximum Subarray (Kadane's Algorithm)
-------------------------------------
Find the contiguous subarray with the largest sum.

Approach: at each index, current = max(num, current + num). Track global max.
O(n) time, O(1) space.
"""


def max_subarray(nums: list[int]) -> int:
    current = best = nums[0]
    for n in nums[1:]:
        current = max(n, current + n)
        best = max(best, current)
    return best


if __name__ == "__main__":
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    print("ok")
