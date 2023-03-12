"""
Valid Palindrome
----------------
Ignore case and non-alphanumeric chars. Two pointers from both ends.
"""


def is_palindrome(s: str) -> bool:
    s = [c.lower() for c in s if c.isalnum()]
    return s == s[::-1]


if __name__ == "__main__":
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("race a car") is False
    print("ok")
