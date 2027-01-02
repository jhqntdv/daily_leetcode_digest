"""
Search Insert Position (LeetCode #35)
Difficulty: Easy
Tag: binary_search

Problem Statement:
Given a sorted array of distinct integers and a target value, return the index if the target is found. 
If not, return the index where it would be if it were inserted in order.

You must write an algorithm with O(log n) runtime complexity.

Examples:
    Example 1:
        Input: nums = [1,3,5,6], target = 5
        Output: 2

    Example 2:
        Input: nums = [1,3,5,6], target = 2
        Output: 1

    Example 3:
        Input: nums = [1,3,5,6], target = 7
        Output: 4

Constraints:
    - 1 <= nums.length <= 10^4
    - -10^4 <= nums[i] <= 10^4
    - nums contains distinct values sorted in ascending order.
    - -10^4 <= target <= 10^4
"""
from typing import List


class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        pass


if __name__ == "__main__":
    sol = Solution()

    # Test Case 1
    nums1, target1 = [1, 3, 5, 6], 5
    print(f"Test 1: {sol.searchInsert(nums1, target1)} (Expected: 2)")

    # Test Case 2
    nums2, target2 = [1, 3, 5, 6], 2
    print(f"Test 2: {sol.searchInsert(nums2, target2)} (Expected: 1)")

    # Test Case 3
    nums3, target3 = [1, 3, 5, 6], 7
    print(f"Test 3: {sol.searchInsert(nums3, target3)} (Expected: 4)")
