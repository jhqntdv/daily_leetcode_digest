from typing import List

class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        """
        Given an m x n binary matrix filled with '0's and '1's, 
        find the largest square containing only '1's and return its area.

        Constraints:
        - m == matrix.length
        - n == matrix[i].length
        - 1 <= m, n <= 300
        - matrix[i][j] is '0' or '1'.
        """
        pass

if __name__ == '__main__':
    solution = Solution()

    # Test Case 1
    matrix1 = [
        ["1", "0", "1", "0", "0"],
        ["1", "0", "1", "1", "1"],
        ["1", "1", "1", "1", "1"],
        ["1", "0", "0", "1", "0"]
    ]
    res1 = solution.maximalSquare(matrix1)
    print(f"Test Case 1 Output: {res1} | Expected: 4")
    assert res1 == 4

    # Test Case 2
    matrix2 = [["0", "1"], ["1", "0"]]
    res2 = solution.maximalSquare(matrix2)
    print(f"Test Case 2 Output: {res2} | Expected: 1")
    assert res2 == 1

    # Test Case 3
    matrix3 = [["0"]]
    res3 = solution.maximalSquare(matrix3)
    print(f"Test Case 3 Output: {res3} | Expected: 0")
    assert res3 == 0

    print("\nAll example test cases passed!")
