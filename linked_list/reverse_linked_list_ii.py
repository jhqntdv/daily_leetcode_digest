"""
Reverse Linked List II (LeetCode #92)
Difficulty: Medium

Given the head of a singly linked list and two integers left and right where left <= right,
reverse the nodes of the list from position left to position right, and return the reversed list.

Note: The position index is 1-indexed.

Example 1:
    Input: head = [1, 2, 3, 4, 5], left = 2, right = 4
    Output: [1, 4, 3, 2, 5]

Example 2:
    Input: head = [5], left = 1, right = 1
    Output: [5]

Example 3:
    Input: head = [1, 2, 3, 4], left = 1, right = 4
    Output: [4, 3, 2, 1]

Constraints:
    - The number of nodes in the list is n.
    - 1 <= n <= 500
    - -500 <= Node.val <= 500
    - 1 <= left <= right <= n

Follow-up:
    Could you do it in one pass?
"""

from typing import Optional, List


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def list_to_linked_list(arr: List[int]) -> Optional[ListNode]:
    dummy = ListNode(0)
    curr = dummy
    for val in arr:
        curr.next = ListNode(val)
        curr = curr.next
    return dummy.next


def linked_list_to_list(head: Optional[ListNode]) -> List[int]:
    res = []
    curr = head
    while curr:
        res.append(curr.val)
        curr = curr.next
    return res


class Solution:
    def reverseBetween(
        self, head: Optional[ListNode], left: int, right: int
    ) -> Optional[ListNode]:
        # TODO: Implement your solution here
        pass


if __name__ == "__main__":
    solution = Solution()

    # Test Case 1
    head1 = list_to_linked_list([1, 2, 3, 4, 5])
    res1 = solution.reverseBetween(head1, 2, 4)
    print("Test 1:", linked_list_to_list(res1), "Expected: [1, 4, 3, 2, 5]")

    # Test Case 2
    head2 = list_to_linked_list([5])
    res2 = solution.reverseBetween(head2, 1, 1)
    print("Test 2:", linked_list_to_list(res2), "Expected: [5]")

    # Test Case 3
    head3 = list_to_linked_list([1, 2, 3, 4])
    res3 = solution.reverseBetween(head3, 1, 4)
    print("Test 3:", linked_list_to_list(res3), "Expected: [4, 3, 2, 1]")
