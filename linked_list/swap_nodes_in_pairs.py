from typing import Optional, List

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        Given a linked list, swap every two adjacent nodes and return its head.
        You must solve the problem without modifying the values in the list's nodes
        (i.e., only nodes themselves may be changed).

        Difficulty: Medium
        Tag: linked_list

        Example 1:
            Input: head = [1,2,3,4]
            Output: [2,1,4,3]

        Example 2:
            Input: head = []
            Output: []

        Example 3:
            Input: head = [1]
            Output: [1]

        Constraints:
            - The number of nodes in the list is in the range [0, 100].
            - 0 <= Node.val <= 100
        """
        # Write your code here
        pass


def build_linked_list(arr: List[int]) -> Optional[ListNode]:
    dummy = ListNode(0)
    curr = dummy
    for val in arr:
        curr.next = ListNode(val)
        curr = curr.next
    return dummy.next


def linked_list_to_list(head: Optional[ListNode]) -> List[int]:
    result = []
    curr = head
    while curr:
        result.append(curr.val)
        curr = curr.next
    return result


if __name__ == '__main__':
    solution = Solution()

    # Test Case 1
    head1 = build_linked_list([1, 2, 3, 4])
    res1 = solution.swapPairs(head1)
    print(f"Test 1 Output: {linked_list_to_list(res1)} (Expected: [2, 1, 4, 3])")

    # Test Case 2
    head2 = build_linked_list([])
    res2 = solution.swapPairs(head2)
    print(f"Test 2 Output: {linked_list_to_list(res2)} (Expected: [])")

    # Test Case 3
    head3 = build_linked_list([1])
    res3 = solution.swapPairs(head3)
    print(f"Test 3 Output: {linked_list_to_list(res3)} (Expected: [1])")
