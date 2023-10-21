"""
Reorder List
------------
Three steps: find middle (slow/fast), reverse second half, merge halves alternately.
"""
from _node import ListNode, from_list, to_list


def reorder(head: ListNode | None) -> None:
    if not head or not head.next:
        return
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    second = slow.next
    slow.next = None
    prev = None
    while second:
        nxt = second.next
        second.next = prev
        prev = second
        second = nxt
    first = head
    while prev:
        t1 = first.next
        t2 = prev.next
        first.next = prev
        prev.next = t1
        first = t1
        prev = t2


if __name__ == "__main__":
    h = from_list([1, 2, 3, 4, 5])
    reorder(h)
    assert to_list(h) == [1, 5, 2, 4, 3]
    print("ok")
