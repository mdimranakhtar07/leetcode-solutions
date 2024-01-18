"""
Trapping Rain Water
-------------------
Two-pointer. Maintain left_max and right_max; water at a bar = min(lmax, rmax) - h.
O(n) time, O(1) space.
"""


def trap(height: list[int]) -> int:
    if not height:
        return 0
    l, r = 0, len(height) - 1
    lmax = rmax = 0
    total = 0
    while l < r:
        if height[l] < height[r]:
            lmax = max(lmax, height[l])
            total += lmax - height[l]
            l += 1
        else:
            rmax = max(rmax, height[r])
            total += rmax - height[r]
            r -= 1
    return total


if __name__ == "__main__":
    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    print("ok")
