"""
Climbing Stairs
---------------
f(n) = f(n-1) + f(n-2). Base: f(1)=1, f(2)=2.
"""


def climb_stairs(n: int) -> int:
    if n <= 2:
        return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b


if __name__ == "__main__":
    assert climb_stairs(5) == 8
    print("ok")
