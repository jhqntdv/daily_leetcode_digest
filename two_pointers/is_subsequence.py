"""
Is Subsequence (LeetCode #392)

Given two strings s and t, return True if s is a subsequence of t, or False otherwise.

A subsequence of a string is a new string that is formed from the original string by deleting
some (can be none) of the characters without disturbing the relative positions of the remaining
characters. (i.e., "ace" is a subsequence of "abcde" while "aec" is not).

Example 1:
Input: s = "abc", t = "ahbgdc"
Output: True

Example 2:
Input: s = "axc", t = "ahbgdc"
Output: False

Example 3:
Input: s = "", t = "ahbgdc"
Output: True

Constraints:
- 0 <= len(s) <= 100
- 0 <= len(t) <= 10^4
- s and t consist only of lowercase English letters.
"""

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # Write your solution here
        pass


if __name__ == '__main__':
    sol = Solution()

    # Example 1
    s1, t1 = "abc", "ahbgdc"
    res1 = sol.isSubsequence(s1, t1)
    print(f"Example 1: s = '{s1}', t = '{t1}' -> Output: {res1} (Expected: True)")

    # Example 2
    s2, t2 = "axc", "ahbgdc"
    res2 = sol.isSubsequence(s2, t2)
    print(f"Example 2: s = '{s2}', t = '{t2}' -> Output: {res2} (Expected: False)")

    # Example 3
    s3, t3 = "", "ahbgdc"
    res3 = sol.isSubsequence(s3, t3)
    print(f"Example 3: s = '{s3}', t = '{t3}' -> Output: {res3} (Expected: True)")
