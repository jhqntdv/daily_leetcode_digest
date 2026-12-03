"""
Summary Ranges (LeetCode #228)

Difficulty: Easy
Tag: Array

Problem Statement:
You are given a sorted unique integer array `nums`.

A range [a,b] is the set of all integers from a to b (inclusive).

Return the smallest sorted list of ranges that cover all the numbers in the array exactly. That is, each element of `nums` is covered by exactly one of the ranges, and there is no integer `x` such that `x` is in one of the ranges but not in `nums`.

Each range [a,b] in the list should be output as:
- "a->b" if a != b
- "a" if a == b

Examples:
Example 1:
    Input: nums = [0,1,2,4,5,7]
    Output: ["0->2","4->5","7"]
    Explanation: The ranges are [0,2] --> "0->2", [4,5] --> "4->5", [7,7] --> "7".

Example 2:
    Input: nums = [0,2,3,4,6,8,9]
    Output: ["0","2->4","6","8->9"]
    Explanation: The ranges are [0,0] --> "0", [2,4] --> "2->4", [6,6] --> "6", [8,9] --> "8->9".

Example 3:
    Input: nums = []
    Output: []

Constraints:
- 0 <= nums.length <= 20
- -2^31 <= nums[i] <= 2^31 - 1
- All the values of nums are unique.
- nums is sorted in ascending order.
"""

from typing import List


class Solution:
    def summaryRanges(self, nums: List[int]) -> List[str]:
        # Write your code here
        pass


if __name__ == '__main__':
    sol = Solution()

    # Test case 1
    nums1 = [0, 1, 2, 4, 5, 7]
    print(f"Test 1 Input: nums = {nums1}")
    print(f"Test 1 Output: {sol.summaryRanges(nums1)}")
    print("Expected: ['0->2', '4->5', '7']\n")

    # Test case 2
    nums2 = [0, 2, 3, 4, 6, 8, 9]
    print(f"Test 2 Input: nums = {nums2}")
    print(f"Test 2 Output: {sol.summaryRanges(nums2)}")
    print("Expected: ['0', '2->4', '6', '8->9']\n")

    # Test case 3
    nums3 = []
    print(f"Test 3 Input: nums = {nums3}")
    print(f"Test 3 Output: {sol.summaryRanges(nums3)}")
    print("Expected: []")
