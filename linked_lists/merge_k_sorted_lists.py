"""
Merge K Sorted Lists
--------------------
Use a min-heap of (val, list_index, node). Pop smallest, push its next.
O(n log k).
"""
import heapq
from _node import ListNode, from_list, to_list


def merge_k(lists: list[ListNode | None]) -> ListNode | None:
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
    dummy = ListNode()
    tail = dummy
    while heap:
        val, i, node = heapq.heappop(heap)
        tail.next = node
        tail = tail.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next


if __name__ == "__main__":
    lists = [from_list([1, 4, 5]), from_list([1, 3, 4]), from_list([2, 6])]
    assert to_list(merge_k(lists)) == [1, 1, 2, 3, 4, 4, 5, 6]
    print("ok")
