class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode:
        """
        Given the heads of two singly linked-lists headA and headB, return the node
        at which the two lists intersect. If the two linked lists have no intersection
        at all, return None.

        Example 1:
        Input: listA = [4,1,8,4,5], listB = [5,6,1,8,4,5], intersected at node with val 8
        Output: Reference to node with value 8

        Example 2:
        Input: listA = [1,9,1,2,4], listB = [3,2,4], intersected at node with val 2
        Output: Reference to node with value 2

        Example 3:
        Input: listA = [2,6,4], listB = [1,5], no intersection
        Output: None

        Constraints:
        - The number of nodes of listA is in m.
        - The number of nodes of listB is in n.
        - 1 <= m, n <= 3 * 10^4
        - 1 <= Node.val <= 10^5
        - intersectVal is 0 if listA and listB do not intersect.
        """
        # Write your solution here
        pass


def create_linked_list(arr):
    if not arr:
        return None
    head = ListNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    return head


if __name__ == '__main__':
    sol = Solution()

    # Test Case 1: Intersect at node 8
    common1 = create_linked_list([8, 4, 5])
    headA1 = create_linked_list([4, 1])
    headA1.next.next = common1
    headB1 = create_linked_list([5, 6, 1])
    headB1.next.next.next = common1
    result1 = sol.getIntersectionNode(headA1, headB1)
    print(f"Test 1 Intersected at node with value: {result1.val if result1 else None}")  # Expected: 8

    # Test Case 2: Intersect at node 2
    common2 = create_linked_list([2, 4])
    headA2 = create_linked_list([1, 9, 1])
    headA2.next.next.next = common2
    headB2 = ListNode(3)
    headB2.next = common2
    result2 = sol.getIntersectionNode(headA2, headB2)
    print(f"Test 2 Intersected at node with value: {result2.val if result2 else None}")  # Expected: 2

    # Test Case 3: No intersection
    headA3 = create_linked_list([2, 6, 4])
    headB3 = create_linked_list([1, 5])
    result3 = sol.getIntersectionNode(headA3, headB3)
    print(f"Test 3 Intersected at node with value: {result3.val if result3 else None}")  # Expected: None
