from typing import List, Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        """
        Given two integer arrays preorder and inorder where preorder is the preorder
        traversal of a binary tree and inorder is the inorder traversal of the same tree,
        construct and return the binary tree.

        Example 1:
            Input: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
            Output: [3,9,20,null,null,15,7]

        Example 2:
            Input: preorder = [-1], inorder = [-1]
            Output: [-1]

        Example 3:
            Input: preorder = [1,2], inorder = [2,1]
            Output: [1,2]

        Constraints:
            - 1 <= preorder.length <= 3000
            - inorder.length == preorder.length
            - -3000 <= preorder[i], inorder[i] <= 3000
            - preorder and inorder consist of unique values.
            - Each value of inorder also appears in preorder.
            - preorder is guaranteed to be the preorder traversal of the tree.
            - inorder is guaranteed to be the inorder traversal of the tree.
        """
        pass


def level_order_list(root: Optional[TreeNode]) -> List[Optional[int]]:
    if not root:
        return []
    result = []
    queue = [root]
    while queue:
        node = queue.pop(0)
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    while result and result[-1] is None:
        result.pop()
    return result


if __name__ == '__main__':
    solution = Solution()

    # Test Case 1
    preorder1, inorder1 = [3, 9, 20, 15, 7], [9, 3, 15, 20, 7]
    tree1 = solution.buildTree(preorder1, inorder1)
    print("Test Case 1 Output:", level_order_list(tree1))  # Expected: [3, 9, 20, None, None, 15, 7]

    # Test Case 2
    preorder2, inorder2 = [-1], [-1]
    tree2 = solution.buildTree(preorder2, inorder2)
    print("Test Case 2 Output:", level_order_list(tree2))  # Expected: [-1]

    # Test Case 3
    preorder3, inorder3 = [1, 2], [2, 1]
    tree3 = solution.buildTree(preorder3, inorder3)
    print("Test Case 3 Output:", level_order_list(tree3))  # Expected: [1, 2]
