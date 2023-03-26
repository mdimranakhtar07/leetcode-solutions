"""
Reverse Linked List
-------------------
Iterative: keep prev, curr. Flip curr.next = prev, advance.
"""
from _node import ListNode, from_list, to_list


def reverse_list(head: ListNode | None) -> ListNode | None:
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


if __name__ == "__main__":
    assert to_list(reverse_list(from_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    print("ok")
