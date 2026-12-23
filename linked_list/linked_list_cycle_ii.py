class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def detectCycle(self, head: ListNode) -> ListNode:
        """
        Given the head of a linked list, return the node where the cycle begins.
        If there is no cycle, return None.

        There is a cycle in a linked list if there is some node in the list that can be reached
        again by continuously following the next pointer. Do not modify the linked list.

        Example 1:
            Input: head = [3,2,0,-4], pos = 1
            Output: node with value 2

        Example 2:
            Input: head = [1,2], pos = 0
            Output: node with value 1

        Example 3:
            Input: head = [1], pos = -1
            Output: None

        Constraints:
            - The number of nodes in the list is in the range [0, 10^4].
            - -10^5 <= Node.val <= 10^5
            - pos is -1 or a valid index in the linked-list.
        """
        pass

if __name__ == '__main__':
    def create_list(vals, pos):
        if not vals:
            return None
        nodes = [ListNode(v) for v in vals]
        for i in range(len(nodes) - 1):
            nodes[i].next = nodes[i + 1]
        if pos != -1:
            nodes[-1].next = nodes[pos]
        return nodes[0]

    sol = Solution()

    # Test 1
    head1 = create_list([3, 2, 0, -4], 1)
    res1 = sol.detectCycle(head1)
    print(f"Test 1: {res1.val if res1 else None} (Expected: 2)")

    # Test 2
    head2 = create_list([1, 2], 0)
    res2 = sol.detectCycle(head2)
    print(f"Test 2: {res2.val if res2 else None} (Expected: 1)")

    # Test 3
    head3 = create_list([1], -1)
    res3 = sol.detectCycle(head3)
    print(f"Test 3: {res3 if res3 is None else res3.val} (Expected: None)")
