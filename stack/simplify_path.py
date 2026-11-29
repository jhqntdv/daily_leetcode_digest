"""
Title: Simplify Path
Difficulty: Medium
Tag: Stack

Problem Statement:
Given an absolute path for a Unix-style file system, which begins with a slash '/', transform it to the simplified canonical path.

In a Unix-style file system:
- A period '.' refers to the current directory.
- A double period '..' refers to the directory up a level.
- Any multiple consecutive slashes (e.g., '//' or '///') are treated as a single slash '/'.
- Any sequence of periods that does not match '.' or '..' is treated as a valid directory/file name (e.g., '...' is a valid directory name).

The canonical path should have the following format:
- The path starts with a single slash '/'.
- Any two directories are separated by a single slash '/'.
- The path does not end with a trailing '/'.
- The path only contains the directories on the path from the root directory to the target file or directory (i.e., no '.' or '..').

Return the simplified canonical path.

Examples:
Example 1:
Input: path = "/home/"
Output: "/home"

Example 2:
Input: path = "/../"
Output: "/"

Example 3:
Input: path = "/home//foo/"
Output: "/home/foo"

Constraints:
- 1 <= path.length <= 3000
- path consists of English letters, digits, period '.', slash '/' or '_'.
- path is a valid absolute Unix path.
"""

class Solution:
    def simplifyPath(self, path: str) -> str:
        # TODO: Implement your solution here
        pass


if __name__ == '__main__':
    sol = Solution()

    # Test Case 1
    path1 = "/home/"
    print(f"Test 1: path = '{path1}'")
    print(f"Output: '{sol.simplifyPath(path1)}' (Expected: '/home')\n")

    # Test Case 2
    path2 = "/../"
    print(f"Test 2: path = '{path2}'")
    print(f"Output: '{sol.simplifyPath(path2)}' (Expected: '/')\n")

    # Test Case 3
    path3 = "/home//foo/"
    print(f"Test 3: path = '{path3}'")
    print(f"Output: '{sol.simplifyPath(path3)}' (Expected: '/home/foo')\n")
