"""
Valid Anagram
-------------
Two strings are anagrams if their sorted forms are equal (or char counts match).
"""
from collections import Counter


def is_anagram(s: str, t: str) -> bool:
    return Counter(s) == Counter(t)


if __name__ == "__main__":
    assert is_anagram("anagram", "nagaram") is True
    assert is_anagram("rat", "car") is False
    print("ok")
