"""
Contains Duplicate
------------------
Return True if any value appears at least twice.
"""


def contains_duplicate(nums: list[int]) -> bool:
    return len(set(nums)) != len(nums)


if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
    print("ok")
