"""
Remove Nth Node From End of List
--------------------------------
Two pointers with n gap. Advance fast n times, then move both until fast is at end.
"""
from _node import ListNode, from_list, to_list


def remove_nth(head: ListNode | None, n: int) -> ListNode | None:
    dummy = ListNode(0, head)
    slow = fast = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return dummy.next


if __name__ == "__main__":
    assert to_list(remove_nth(from_list([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    print("ok")
