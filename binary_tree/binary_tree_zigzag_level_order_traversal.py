from typing import List, Optional
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        """
        Given the root of a binary tree, return the zigzag level order traversal
        of its nodes' values. (i.e., from left to right, then right to left for the
        next level and alternate between).

        Constraints:
        - The number of nodes in the tree is in the range [0, 2000].
        - -100 <= Node.val <= 100
        """
        pass

def build_tree(nodes: List[Optional[int]]) -> Optional[TreeNode]:
    if not nodes:
        return None
    root = TreeNode(nodes[0])
    queue = deque([root])
    i = 1
    while queue and i < len(nodes):
        curr = queue.popleft()
        if i < len(nodes) and nodes[i] is not None:
            curr.left = TreeNode(nodes[i])
            queue.append(curr.left)
        i += 1
        if i < len(nodes) and nodes[i] is not None:
            curr.right = TreeNode(nodes[i])
            queue.append(curr.right)
        i += 1
    return root

if __name__ == '__main__':
    sol = Solution()

    # Test Case 1
    # Input: root = [3,9,20,null,null,15,7]
    # Expected Output: [[3],[20,9],[15,7]]
    tree1 = build_tree([3, 9, 20, None, None, 15, 7])
    print(f"Test 1: {sol.zigzagLevelOrder(tree1)}")

    # Test Case 2
    # Input: root = [1]
    # Expected Output: [[1]]
    tree2 = build_tree([1])
    print(f"Test 2: {sol.zigzagLevelOrder(tree2)}")

    # Test Case 3
    # Input: root = []
    # Expected Output: []
    tree3 = build_tree([])
    print(f"Test 3: {sol.zigzagLevelOrder(tree3)}")
