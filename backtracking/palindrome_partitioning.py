"""
Problem: Palindrome Partitioning
Difficulty: Medium
LeetCode ID: 131

Given a string s, partition s such that every substring of the partition is a palindrome. 
Return all possible palindrome partitioning of s.

A palindrome string is a string that reads the same backward as forward.

Example 1:
    Input: s = "aab"
    Output: [["a","a","b"],["aa","b"]]

Example 2:
    Input: s = "a"
    Output: [["a"]]

Example 3:
    Input: s = "aba"
    Output: [["a","b","a"],["aba"]]

Constraints:
    - 1 <= s.length <= 16
    - s contains only lowercase English letters.
"""


class Solution:
    def partition(self, s: str) -> list[list[str]]:
        pass


if __name__ == "__main__":
    solution = Solution()

    # Test Case 1
    s1 = "aab"
    print(f"Test 1: s = '{s1}'")
    print(f"Output: {solution.partition(s1)}")
    print("Expected: [['a', 'a', 'b'], ['aa', 'b']]\n")

    # Test Case 2
    s2 = "a"
    print(f"Test 2: s = '{s2}'")
    print(f"Output: {solution.partition(s2)}")
    print("Expected: [['a']]\n")

    # Test Case 3
    s3 = "aba"
    print(f"Test 3: s = '{s3}'")
    print(f"Output: {solution.partition(s3)}")
    print("Expected: [['a', 'b', 'a'], ['aba']]\n")
