class Solution:
    def countPrimes(self, n: int) -> int:
        """
        Given an integer n, return the number of prime numbers that are strictly less than n.

        Example 1:
        Input: n = 10
        Output: 4
        Explanation: There are 4 prime numbers less than 10, which are 2, 3, 5, 7.

        Example 2:
        Input: n = 0
        Output: 0

        Example 3:
        Input: n = 1
        Output: 0

        Constraints:
        - 0 <= n <= 5 * 10^6
        """
        pass


if __name__ == '__main__':
    solution = Solution()

    # Example 1
    n1 = 10
    print(f"Example 1 Output: {solution.countPrimes(n1)} (Expected: 4)")

    # Example 2
    n2 = 0
    print(f"Example 2 Output: {solution.countPrimes(n2)} (Expected: 0)")

    # Example 3
    n3 = 1
    print(f"Example 3 Output: {solution.countPrimes(n3)} (Expected: 0)")
