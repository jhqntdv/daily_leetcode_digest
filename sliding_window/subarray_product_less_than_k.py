class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        """
        Given an array of integers nums and an integer k, return the number of
        contiguous subarrays where the product of all the elements in the subarray
        is strictly less than k.

        Example 1:
        Input: nums = [10, 5, 2, 6], k = 100
        Output: 8
        Explanation: The 8 subarrays that have product less than 100 are:
        [10], [5], [2], [6], [10, 5], [5, 2], [2, 6], [5, 2, 6].
        Note that [10, 5, 2] = 100 is not less than 100.

        Example 2:
        Input: nums = [1, 2, 3], k = 0
        Output: 0

        Example 3:
        Input: nums = [1, 1, 1], k = 2
        Output: 6
        Explanation: All single elements, all pairs, and the full array have product < 2.
        [1], [1], [1], [1, 1], [1, 1], [1, 1, 1]

        Constraints:
        1 <= nums.length <= 3 * 10^4
        1 <= nums[i] <= 1000
        0 <= k <= 10^6
        """
        # Write your code here
        pass


if __name__ == '__main__':
    sol = Solution()

    # Test cases
    test_cases = [
        ([10, 5, 2, 6], 100, 8),
        ([1, 2, 3], 0, 0),
        ([1, 1, 1], 2, 6)
    ]

    for nums, k, expected in test_cases:
        result = sol.numSubarrayProductLessThanK(nums, k)
        print(f"Input: nums={nums}, k={k}, Expected: {expected}, Got: {result}")
        assert result == expected, f"Test failed for nums={nums}, k={k}. Expected {expected}, got {result}"
    print("All test cases passed!")
