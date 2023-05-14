"""
Linked List Cycle
-----------------
Floyd's tortoise & hare. If there's a cycle, fast meets slow.
"""
from _node import ListNode


def has_cycle(head: ListNode | None) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
