from typing import List

class Solution:
    """
    Fruit Into Baskets

    You are visiting a farm that has a single row of fruit trees arranged from left to right.
    The trees are represented by an integer array `fruits` where `fruits[i]` is the type of fruit the `i-th` tree produces.

    You have two baskets, and each basket can only hold a single type of fruit. There is no limit on the amount of fruit each basket can hold.
    Starting from any tree of your choice, you must collect fruit from every tree (including the start tree) while moving to the right.
    The fruits picked must fit in one of your two baskets.
    You must stop once you reach a tree with a fruit type that cannot fit in your baskets.

    Given the integer array `fruits`, return the maximum number of fruits you can pick.

    Example 1:
    Input: fruits = [1,2,1]
    Output: 3
    Explanation: We can pick from all 3 trees.

    Example 2:
    Input: fruits = [0,1,2,2]
    Output: 3
    Explanation: We can pick from trees [1,2,2].
    If we had started at the first tree, we would only pick [0,1].

    Example 3:
    Input: fruits = [1,2,3,2,2]
    Output: 4
    Explanation: We can pick from trees [2,3,2,2].
    If we had started at the first tree, we would pick [1,2].

    Constraints:
    - 1 <= fruits.length <= 10^5
    - 0 <= fruits[i] < fruits.length
    """
    def totalFruit(self, fruits: List[int]) -> int:
        pass


if __name__ == '__main__':
    sol = Solution()

    # Test case 1
    fruits1 = [1, 2, 1]
    print(f"Test 1: fruits = {fruits1}")
    print(f"Output: {sol.totalFruit(fruits1)}")  # Expected: 3
    print()

    # Test case 2
    fruits2 = [0, 1, 2, 2]
    print(f"Test 2: fruits = {fruits2}")
    print(f"Output: {sol.totalFruit(fruits2)}")  # Expected: 3
    print()

    # Test case 3
    fruits3 = [1, 2, 3, 2, 2]
    print(f"Test 3: fruits = {fruits3}")
    print(f"Output: {sol.totalFruit(fruits3)}")  # Expected: 4
