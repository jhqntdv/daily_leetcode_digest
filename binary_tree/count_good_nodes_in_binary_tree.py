"""
LeetCode 1448: Count Good Nodes in Binary Tree
Difficulty: Medium

Problem Statement:
Given a binary tree root, a node X in the tree is named good if in the path
from the root to X there are no nodes with a value greater than X.

Return the number of good nodes in the binary tree.

Example 1:
    Input: root = [3,1,4,3,null,1,5]
    Output: 4
    Explanation:
        Root Node (3) is always a good node.
        Node 4 -> (3,4) is the maximum value on its path.
        Node 5 -> (3,4,5) is the maximum value on its path.
        Node 3 -> (3,1,3) is the maximum value on its path (3 >= 3 >= 1).

Example 2:
    Input: root = [3,3,null,4,2]
    Output: 3
    Explanation:
        Node 2 -> (3, 3, 2) is not good because 3 > 2.

Example 3:
    Input: root = [1]
    Output: 1
    Explanation:
        Root is considered good.

Constraints:
    - The number of nodes in the binary tree is in the range [1, 10^5].
    - Each node's value is between [-10^4, 10^4].
"""

from typing import Optional, List
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # TODO: Implement your solution here
        pass


def build_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
    """Helper to reconstruct binary tree from level-order list."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        curr = queue.popleft()
        if i < len(values) and values[i] is not None:
            curr.left = TreeNode(values[i])
            queue.append(curr.left)
        i += 1
        if i < len(values) and values[i] is not None:
            curr.right = TreeNode(values[i])
            queue.append(curr.right)
        i += 1
    return root


if __name__ == "__main__":
    solution = Solution()

    # Test Case 1
    tree1 = build_tree([3, 1, 4, 3, None, 1, 5])
    expected1 = 4
    actual1 = solution.goodNodes(tree1)
    print(f"Test Case 1: Expected={expected1}, Got={actual1}")

    # Test Case 2
    tree2 = build_tree([3, 3, None, 4, 2])
    expected2 = 3
    actual2 = solution.goodNodes(tree2)
    print(f"Test Case 2: Expected={expected2}, Got={actual2}")

    # Test Case 3
    tree3 = build_tree([1])
    expected3 = 1
    actual3 = solution.goodNodes(tree3)
    print(f"Test Case 3: Expected={expected3}, Got={actual3}")
