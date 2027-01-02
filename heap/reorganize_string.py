"""
Reorganize String (LeetCode #767)
Difficulty: Medium

Given a string s, rearrange the characters of s so that any two adjacent characters are not the same.

Return any valid rearrangement of s or return "" if not possible.

Example 1:
Input: s = "aab"
Output: "aba"

Example 2:
Input: s = "aaab"
Output: ""

Example 3:
Input: s = "vvvlo"
Output: "vlvov"

Constraints:
- 1 <= s.length <= 500
- s consists of lowercase English letters.
"""

import collections
import heapq


class Solution:
    def reorganizeString(self, s: str) -> str:
        # TODO: Implement your solution here
        pass


if __name__ == '__main__':
    sol = Solution()

    # Example 1
    s1 = "aab"
    print(f"Input: s = '{s1}'")
    print(f"Output: '{sol.reorganizeString(s1)}'\n")

    # Example 2
    s2 = "aaab"
    print(f"Input: s = '{s2}'")
    print(f"Output: '{sol.reorganizeString(s2)}'\n")

    # Example 3
    s3 = "vvvlo"
    print(f"Input: s = '{s3}'")
    print(f"Output: '{sol.reorganizeString(s3)}'\n")
