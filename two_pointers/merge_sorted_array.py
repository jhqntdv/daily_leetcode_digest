class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.

        Given two sorted integer arrays nums1 and nums2, merge nums2 into nums1 as one sorted array.

        The number of elements initialized in nums1 and nums2 are m and n respectively.
        You may assume that nums1 has a size equal to m + n (i.e., it has enough space to hold
        additional elements from nums2).

        Example 1:
        Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
        Output: [1,2,2,3,5,6]
        Explanation: The arrays we are merging are [1,2,3] and [2,5,6].
        The result of the merge is [1,2,2,3,5,6] with the underlined elements coming from nums2.

        Example 2:
        Input: nums1 = [1], m = 1, nums2 = [], n = 0
        Output: [1]
        Explanation: The arrays we are merging are [1] and [].
        The result of the merge is [1].

        Example 3:
        Input: nums1 = [0], m = 0, nums2 = [1], n = 1
        Output: [1]
        Explanation: The arrays we are merging are [] and [1].
        The result of the merge is [1]. Note that because m = 0, there are no elements in nums1.
        The 0 is just a placeholder to ensure the final array has a size of n.

        Constraints:
        nums1.length == m + n
        nums2.length == n
        0 <= m, n <= 200
        1 <= m + n <= 200
        -10^9 <= nums1[i], nums2[i] <= 10^9
        nums1 and nums2 are sorted in non-decreasing order.
        """
        # Your code here
        pass


if __name__ == '__main__':
    s = Solution()

    # Test Case 1
    nums1_1 = [1, 2, 3, 0, 0, 0]
    m1 = 3
    nums2_1 = [2, 5, 6]
    n1 = 3
    s.merge(nums1_1, m1, nums2_1, n1)
    print(f"Test Case 1: Merged nums1: {nums1_1} (Expected: [1, 2, 2, 3, 5, 6])")
    assert nums1_1 == [1, 2, 2, 3, 5, 6], f"Test Case 1 Failed: Expected [1,2,2,3,5,6], got {nums1_1}"

    # Test Case 2
    nums1_2 = [1]
    m2 = 1
    nums2_2 = []
    n2 = 0
    s.merge(nums1_2, m2, nums2_2, n2)
    print(f"Test Case 2: Merged nums1: {nums1_2} (Expected: [1])")
    assert nums1_2 == [1], f"Test Case 2 Failed: Expected [1], got {nums1_2}"

    # Test Case 3
    nums1_3 = [0]
    m3 = 0
    nums2_3 = [1]
    n3 = 1
    s.merge(nums1_3, m3, nums2_3, n3)
    print(f"Test Case 3: Merged nums1: {nums1_3} (Expected: [1])")
    assert nums1_3 == [1], f"Test Case 3 Failed: Expected [1], got {nums1_3}"

    print("All test cases passed!")
