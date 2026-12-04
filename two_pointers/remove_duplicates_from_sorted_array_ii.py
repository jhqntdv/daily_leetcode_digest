from typing import List

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        """
        Given an integer array nums sorted in non-decreasing order, remove some duplicates
        in-place such that each unique element appears at most twice. The relative order
        of the elements should be kept the same.

        Return the number of elements in nums after removing the extra duplicates.

        Do not allocate extra space for another array. You must do this by modifying the
        input array in-place with O(1) extra memory.

        Example 1:
        Input: nums = [1,1,1,2,2,3]
        Output: 5, nums = [1,1,2,2,3,_]
        Explanation: Your function should return k = 5, with the first five elements of nums being 1, 1, 2, 2, and 3 respectively.

        Example 2:
        Input: nums = [0,0,1,1,1,1,2,3,3]
        Output: 7, nums = [0,0,1,1,2,3,3,_,_]
        Explanation: Your function should return k = 7, with the first seven elements of nums being 0, 0, 1, 1, 2, 3, and 3 respectively.

        Example 3:
        Input: nums = [1,2,2,2,3,4,4,4,5]
        Output: 7, nums = [1,2,2,3,4,4,5,_,_]
        Explanation: Your function should return k = 7, with the first seven elements of nums being 1, 2, 2, 3, 4, 4, and 5 respectively.

        Constraints:
        - 1 <= nums.length <= 3 * 10^4
        - -10^4 <= nums[i] <= 10^4
        - nums is sorted in non-decreasing order.
        """
        # Write your solution here
        pass

if __name__ == '__main__':
    solution = Solution()

    # Test Case 1
    nums1 = [1, 1, 1, 2, 2, 3]
    k1 = solution.removeDuplicates(nums1)
    print(f"Test 1 - k: {k1}, modified array: {nums1[:k1]}")

    # Test Case 2
    nums2 = [0, 0, 1, 1, 1, 1, 2, 3, 3]
    k2 = solution.removeDuplicates(nums2)
    print(f"Test 2 - k: {k2}, modified array: {nums2[:k2]}")

    # Test Case 3
    nums3 = [1, 2, 2, 2, 3, 4, 4, 4, 5]
    k3 = solution.removeDuplicates(nums3)
    print(f"Test 3 - k: {k3}, modified array: {nums3[:k3]}")
