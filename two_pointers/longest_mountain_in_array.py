class Solution:
    def longestMountain(self, arr: list[int]) -> int:
        """
        You may recall that an array arr is a mountain array if and only if:
        - arr.length >= 3
        - There exists some index i with 0 < i < arr.length - 1 such that:
          - arr[0] < arr[1] < ... < arr[i-1] < arr[i]
          - arr[i] > arr[i+1] > ... > arr[arr.length - 1]

        Given an integer array arr, return the length of the longest subarray of arr which is a mountain.
        Return 0 if no mountain subarray exists.
        """
        # Your code goes here
        pass

if __name__ == '__main__':
    s = Solution()
    
    # Example 1:
    arr1 = [2,1,4,7,3,2,5]
    expected1 = 5
    result1 = s.longestMountain(arr1)
    print(f"Input: {arr1}, Output: {result1}, Expected: {expected1}")
    assert result1 == expected1, f"Test 1 Failed: Expected {expected1}, Got {result1}"

    # Example 2:
    arr2 = [2,2,2]
    expected2 = 0
    result2 = s.longestMountain(arr2)
    print(f"Input: {arr2}, Output: {result2}, Expected: {expected2}")
    assert result2 == expected2, f"Test 2 Failed: Expected {expected2}, Got {result2}"

    # Example 3:
    arr3 = [0,1,2,3,4,5,4,3,2,1,0]
    expected3 = 11
    result3 = s.longestMountain(arr3)
    print(f"Input: {arr3}, Output: {result3}, Expected: {expected3}")
    assert result3 == expected3, f"Test 3 Failed: Expected {expected3}, Got {result3}"

    print("All test cases passed!")
