class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        """
        Given two strings s and t, return True if they are equal when both are entered
        into empty text editors. '#' means a backspace character.

        Note that after backspacing an empty text, the text will continue being empty.
        """
        pass


if __name__ == '__main__':
    solution = Solution()

    # Example 1
    s1, t1 = "ab#c", "ad#c"
    res1 = solution.backspaceCompare(s1, t1)
    print(f"Example 1: s = '{s1}', t = '{t1}' -> Result: {res1} (Expected: True)")

    # Example 2
    s2, t2 = "ab##", "c#d#"
    res2 = solution.backspaceCompare(s2, t2)
    print(f"Example 2: s = '{s2}', t = '{t2}' -> Result: {res2} (Expected: True)")

    # Example 3
    s3, t3 = "a#c", "b"
    res3 = solution.backspaceCompare(s3, t3)
    print(f"Example 3: s = '{s3}', t = '{t3}' -> Result: {res3} (Expected: False)")
