from typing import List

class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        """
        Given a collection of candidate numbers (candidates) and a target number (target),
        find all unique combinations in candidates where the candidate numbers sum to target.

        Each number in candidates may only be used once in the combination.
        Note: The solution set must not contain duplicate combinations.
        """
        # Write your solution here
        pass

if __name__ == '__main__':
    sol = Solution()

    # Example 1
    candidates1 = [10, 1, 2, 7, 6, 1, 5]
    target1 = 8
    print(f"Example 1 Output: {sol.combinationSum2(candidates1, target1)}")
    # Expected Output: [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]

    # Example 2
    candidates2 = [2, 5, 2, 1, 2]
    target2 = 5
    print(f"Example 2 Output: {sol.combinationSum2(candidates2, target2)}")
    # Expected Output: [[1, 2, 2], [5]]

    # Example 3
    candidates3 = [2, 3, 5]
    target3 = 8
    print(f"Example 3 Output: {sol.combinationSum2(candidates3, target3)}")
    # Expected Output: []
