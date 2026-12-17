from typing import List

class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        """
        Given an integer array nums of length n and an integer target, find three integers in nums 
        such that the sum is closest to target.

        Return the sum of the three integers.

        Constraints:
        - 3 <= nums.length <= 500
        - -1000 <= nums[i] <= 1000
        - -10^4 <= target <= 10^4
        """
        pass

if __name__ == '__main__':
    sol = Solution()
    
    # Test Case 1
    nums1, target1 = [-1, 2, 1, -4], 1
    print(f"Test 1: nums = {nums1}, target = {target1} -> Output: {sol.threeSumClosest(nums1, target1)} (Expected: 2)")

    # Test Case 2
    nums2, target2 = [0, 0, 0], 1
    print(f"Test 2: nums = {nums2}, target = {target2} -> Output: {sol.threeSumClosest(nums2, target2)} (Expected: 0)")

    # Test Case 3
    nums3, target3 = [1, 1, 1, 0], -100
    print(f"Test 3: nums = {nums3}, target = {target3} -> Output: {sol.threeSumClosest(nums3, target3)} (Expected: 3)")