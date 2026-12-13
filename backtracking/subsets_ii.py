"""
Subsets II (LeetCode #90)
Difficulty: Medium

Given an integer array nums that may contain duplicates, return all possible 
subsets (the power set).

The solution set must not contain duplicate subsets. Return the solution in any order.

Example 1:
Input: nums = [1, 2, 2]
Output: [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]

Example 2:
Input: nums = [0]
Output: [[], [0]]

Example 3:
Input: nums = [4, 4, 4, 1, 4]
Output: [[], [1], [1, 4], [1, 4, 4], [1, 4, 4, 4], [1, 4, 4, 4, 4], [4], [4, 4], [4, 4, 4], [4, 4, 4, 4]]

Constraints:
- 1 <= nums.length <= 10
- -10 <= nums[i] <= 10
"""

from typing import List


class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # TODO: Implement solution
        pass


if __name__ == "__main__":
    solution = Solution()

    def normalize(subsets: List[List[int]]) -> List[List[int]]:
        return sorted([sorted(s) for s in subsets])

    # Test Case 1
    nums1 = [1, 2, 2]
    res1 = solution.subsetsWithDup(nums1)
    print(f"Test Case 1: {normalize(res1) if res1 is not None else None}")

    # Test Case 2
    nums2 = [0]
    res2 = solution.subsetsWithDup(nums2)
    print(f"Test Case 2: {normalize(res2) if res2 is not None else None}")

    # Test Case 3
    nums3 = [4, 4, 4, 1, 4]
    res3 = solution.subsetsWithDup(nums3)
    print(f"Test Case 3: {normalize(res3) if res3 is not None else None}")
