"""
Merge Two Sorted Lists
----------------------
Dummy head, compare and link smaller. O(n + m) time.
"""
from _node import ListNode, from_list, to_list


def merge(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    dummy = ListNode()
    tail = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 or l2
    return dummy.next


if __name__ == "__main__":
    a = from_list([1, 2, 4])
    b = from_list([1, 3, 4])
    assert to_list(merge(a, b)) == [1, 1, 2, 3, 3, 4]
    print("ok")
