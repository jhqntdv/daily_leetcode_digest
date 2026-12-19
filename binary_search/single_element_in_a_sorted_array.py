"""
Single Element in a Sorted Array (Medium)

You are given a sorted array consisting of only integers where every element appears exactly twice,
except for one element which appears exactly once.

Return the single element that appears only once.

Your solution must run in O(log n) time and O(1) space.

Example 1:
    Input: nums = [1,1,2,3,3,4,4,8,8]
    Output: 2

Example 2:
    Input: nums = [3,3,7,7,10,11,11]
    Output: 10

Example 3:
    Input: nums = [1,1,2]
    Output: 2

Constraints:
    - 1 <= nums.length <= 10^5
    - 0 <= nums[i] <= 10^5
    - nums is sorted in non-decreasing order.
    - Every element in nums appears twice except for one element which appears once.
"""

from typing import List

class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        pass


if __name__ == '__main__':
    sol = Solution()
    
    # Test case 1
    nums1 = [1, 1, 2, 3, 3, 4, 4, 8, 8]
    print(f"Test 1: {sol.singleNonDuplicate(nums1)} (Expected: 2)")
    
    # Test case 2
    nums2 = [3, 3, 7, 7, 10, 11, 11]
    print(f"Test 2: {sol.singleNonDuplicate(nums2)} (Expected: 10)")
    
    # Test case 3
    nums3 = [1, 1, 2]
    print(f"Test 3: {sol.singleNonDuplicate(nums3)} (Expected: 2)")
