"""
Capacity To Ship Packages Within D Days (LeetCode #1011)
Difficulty: Medium

A conveyor belt has packages that must be shipped from one port to another within `days` days.

The i-th package on the conveyor belt has a weight of weights[i]. Each day, we load the ship with packages
on the conveyor belt (in the order given by weights). We may not load more weight than the maximum weight capacity of the ship.

Return the least weight capacity of the ship that will result in all the packages on the conveyor belt being shipped within `days` days.

Examples:
    Example 1:
        Input: weights = [1,2,3,4,5,6,7,8,9,10], days = 5
        Output: 15
        Explanation: A ship capacity of 15 is the minimum to ship all the packages in 5 days like this:
        1st day: 1, 2, 3, 4, 5
        2nd day: 6, 7
        3rd day: 8
        4th day: 9
        5th day: 10

    Example 2:
        Input: weights = [3,2,2,4,1,4], days = 3
        Output: 6
        Explanation: A ship capacity of 6 is the minimum to ship all the packages in 3 days like this:
        1st day: 3, 2
        2nd day: 2, 4
        3rd day: 1, 4

    Example 3:
        Input: weights = [1,2,3,1,1], days = 4
        Output: 3
        Explanation:
        1st day: 1, 2
        2nd day: 3
        3rd day: 1
        4th day: 1

Constraints:
    - 1 <= days <= weights.length <= 5 * 10^4
    - 1 <= weights[i] <= 500
"""
from typing import List


class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        pass


if __name__ == '__main__':
    solution = Solution()

    # Test Case 1
    w1, d1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5
    print(f"Test 1: weights={w1}, days={d1}")
    print(f"Result: {solution.shipWithinDays(w1, d1)} | Expected: 15\n")

    # Test Case 2
    w2, d2 = [3, 2, 2, 4, 1, 4], 3
    print(f"Test 2: weights={w2}, days={d2}")
    print(f"Result: {solution.shipWithinDays(w2, d2)} | Expected: 6\n")

    # Test Case 3
    w3, d3 = [1, 2, 3, 1, 1], 4
    print(f"Test 3: weights={w3}, days={d3}")
    print(f"Result: {solution.shipWithinDays(w3, d3)} | Expected: 3")
