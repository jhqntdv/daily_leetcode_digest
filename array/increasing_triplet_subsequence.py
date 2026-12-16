"""
LeetCode 334: Increasing Triplet Subsequence
Difficulty: Medium

Given an integer array nums, return True if there exists a triple of indices (i, j, k)
such that i < j < k and nums[i] < nums[j] < nums[k]. If no such indices exist, return False.

Example 1:
    Input: nums = [1,2,3,4,5]
    Output: True
    Explanation: Any triplet where i < j < k is valid.

Example 2:
    Input: nums = [5,4,3,2,1]
    Output: False
    Explanation: No triplet exists.

Example 3:
    Input: nums = [2,1,5,0,4,6]
    Output: True
    Explanation: The triplet (0, 4, 6) is valid because nums[3] == 0 < nums[4] == 4 < nums[5] == 6.

Constraints:
    - 1 <= nums.length <= 5 * 10^5
    - -2^31 <= nums[i] <= 2^31 - 1
"""

from typing import List


def increasingTriplet(nums: List[int]) -> bool:
    first = second = float("inf")

    for num in nums:
        if num <= first:
            first = num
        elif num <= second:
            second = num
        else:
            return True

    return False


if __name__ == "__main__":
    # Test Case 1
    nums1 = [1, 2, 3, 4, 5]
    print(f"Test Case 1: nums = {nums1} -> Result: {increasingTriplet(nums1)} (Expected: True)")

    # Test Case 2
    nums2 = [5, 4, 3, 2, 1]
    print(f"Test Case 2: nums = {nums2} -> Result: {increasingTriplet(nums2)} (Expected: False)")

    # Test Case 3
    nums3 = [2, 1, 5, 0, 4, 6]
    print(f"Test Case 3: nums = {nums3} -> Result: {increasingTriplet(nums3)} (Expected: True)")
