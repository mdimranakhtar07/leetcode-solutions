"""
Two Sum
-------
Given an array of integers nums and a target, return indices of the two numbers
that add up to target.

Approach: single-pass hash map. For each number, check if (target - num) was
already seen. O(n) time, O(n) space.
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    print("ok")
