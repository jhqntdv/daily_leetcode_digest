class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        """
        You have a long flowerbed in which some of the plots are planted, and some are not.
        However, flowers cannot be planted in adjacent plots.

        Given an integer array flowerbed containing 0's and 1's, where 0 means empty and 1 means not empty,
        and an integer n, return true if n new flowers can be planted in the flowerbed without violating
        the no-adjacent-flowers rule and false otherwise.

        Constraints:
        - 1 <= flowerbed.length <= 2 * 10^4
        - flowerbed[i] is 0 or 1.
        - There are no two adjacent flowers in flowerbed.
        - 0 <= n <= flowerbed.length
        """
        # Write your solution here
        pass


if __name__ == '__main__':
    sol = Solution()

    # Test case 1
    flowerbed1, n1 = [1, 0, 0, 0, 1], 1
    print(f"Test Case 1: flowerbed={flowerbed1}, n={n1} => Output: {sol.canPlaceFlowers(flowerbed1, n1)} (Expected: True)")

    # Test case 2
    flowerbed2, n2 = [1, 0, 0, 0, 1], 2
    print(f"Test Case 2: flowerbed={flowerbed2}, n={n2} => Output: {sol.canPlaceFlowers(flowerbed2, n2)} (Expected: False)")

    # Test case 3
    flowerbed3, n3 = [0, 0, 1, 0, 0], 1
    print(f"Test Case 3: flowerbed={flowerbed3}, n={n3} => Output: {sol.canPlaceFlowers(flowerbed3, n3)} (Expected: True)")
