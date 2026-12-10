"""
Minimum Number of Arrows to Burst Balloons

There are some spherical balloons taped onto a flat wall that represents the XY-plane.
The balloons are represented as a 2D integer array points where points[i] = [xstart, xend]
denotes a balloon whose horizontal diameter stretches between xstart and xend.

Arrows can be shot vertically directly up from different points along the x-axis. A balloon with
[xstart, xend] is burst by an arrow shot at x if xstart <= x <= xend. There is no limit to the
number of arrows that can be shot. A single arrow shot keeps traveling up infinitely, bursting
any balloons in its path.

Given the array points, return the minimum number of arrows that must be shot to burst all balloons.

Example 1:
    Input: points = [[10,16],[2,8],[1,6],[7,12]]
    Output: 2
    Explanation: The balloons can be burst by 2 arrows:
    - Shoot an arrow at x = 6, bursting the balloons [2,8] and [1,6].
    - Shoot an arrow at x = 11, bursting the balloons [10,16] and [7,12].

Example 2:
    Input: points = [[1,2],[3,4],[5,6],[7,8]]
    Output: 4
    Explanation: One arrow needs to be shot for each balloon for a total of 4 arrows.

Example 3:
    Input: points = [[1,2],[2,3],[3,4],[4,5]]
    Output: 2
    Explanation: The balloons can be burst by 2 arrows:
    - Shoot an arrow at x = 2, bursting the balloons [1,2] and [2,3].
    - Shoot an arrow at x = 4, bursting the balloons [3,4] and [4,5].

Constraints:
    - 1 <= points.length <= 10^5
    - points[i].length == 2
    - -2^31 <= xstart < xend <= 2^31 - 1
"""

from typing import List


class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        pass


if __name__ == '__main__':
    solution = Solution()

    # Test Case 1
    points1 = [[10, 16], [2, 8], [1, 6], [7, 12]]
    print(f"Test 1: {solution.findMinArrowShots(points1)} (Expected: 2)")

    # Test Case 2
    points2 = [[1, 2], [3, 4], [5, 6], [7, 8]]
    print(f"Test 2: {solution.findMinArrowShots(points2)} (Expected: 4)")

    # Test Case 3
    points3 = [[1, 2], [2, 3], [3, 4], [4, 5]]
    print(f"Test 3: {solution.findMinArrowShots(points3)} (Expected: 2)")
