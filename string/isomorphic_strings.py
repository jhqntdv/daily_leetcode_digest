"""
205. Isomorphic Strings (Easy)

Given two strings s and t, determine if they are isomorphic.

Two strings s and t are isomorphic if the characters in s can be replaced to get t.

All occurrences of a character must be replaced with another character while preserving 
the order of characters. No two characters may map to the same character, but a character 
may map to itself.

Example 1:
Input: s = "egg", t = "add"
Output: True

Example 2:
Input: s = "foo", t = "bar"
Output: False

Example 3:
Input: s = "paper", t = "title"
Output: True

Constraints:
- 1 <= s.length <= 5 * 10^4
- t.length == s.length
- s and t consist of any valid ascii character.
"""

class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        pass


if __name__ == '__main__':
    sol = Solution()
    
    # Test Case 1
    s1, t1 = "egg", "add"
    print(f"Test 1: s = '{s1}', t = '{t1}' -> Output: {sol.isIsomorphic(s1, t1)} (Expected: True)")
    
    # Test Case 2
    s2, t2 = "foo", "bar"
    print(f"Test 2: s = '{s2}', t = '{t2}' -> Output: {sol.isIsomorphic(s2, t2)} (Expected: False)")
    
    # Test Case 3
    s3, t3 = "paper", "title"
    print(f"Test 3: s = '{s3}', t = '{t3}' -> Output: {sol.isIsomorphic(s3, t3)} (Expected: True)")
