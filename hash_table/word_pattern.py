class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        """
        Given a pattern and a string s, find if s follows the same pattern.
        
        Here follow means a full match, such that there is a bijection between 
        a letter in pattern and a non-empty word in s.

        Constraints:
            - 1 <= pattern.length <= 300
            - pattern contains only lowercase English letters.
            - 1 <= s.length <= 3000
            - s contains only lowercase English letters and spaces ' '.
            - s does not contain any leading or trailing spaces.
            - All the words in s are separated by a single space.
        """
        pass


if __name__ == '__main__':
    solution = Solution()

    # Test Case 1
    pattern1 = "abba"
    s1 = "dog cat cat dog"
    print(f"Test 1: pattern = '{pattern1}', s = '{s1}'")
    print(f"Output: {solution.wordPattern(pattern1, s1)}")  # Expected: True
    print()

    # Test Case 2
    pattern2 = "abba"
    s2 = "dog cat cat fish"
    print(f"Test 2: pattern = '{pattern2}', s = '{s2}'")
    print(f"Output: {solution.wordPattern(pattern2, s2)}")  # Expected: False
    print()

    # Test Case 3
    pattern3 = "aaaa"
    s3 = "dog cat cat dog"
    print(f"Test 3: pattern = '{pattern3}', s = '{s3}'")
    print(f"Output: {solution.wordPattern(pattern3, s3)}")  # Expected: False
    print()
