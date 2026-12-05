"""
LeetCode: Online Stock Span (Medium)

Design an algorithm that collects daily price quotes for some stock and returns 
the span of that stock's price for the current day.

The span of the stock's price in one day is the maximum number of consecutive 
days (starting from that day and going backward) for which the stock price was 
less than or equal to the price of that day.

- For example, if the prices of the stock in the last four days were [7, 34, 1, 2], 
  and the price of the stock today is 8, then the span of today is 3 because starting 
  from today, the price was less than or equal to 8 for 3 consecutive days (1, 2, and 8).
- If the prices of the stock in the last four days were [7, 34, 1, 2], and the price 
  of the stock today is 1, then the span of today is 1 because starting from today, 
  the price was less than or equal to 1 for only 1 day (today).

Implement the StockSpanner class:
- StockSpanner() Initializes the object of the class.
- int next(int price) Returns the span of the stock's price given today's price.

Example 1:
    Input: ["StockSpanner", "next", "next", "next", "next", "next", "next", "next"]
           [[], [100], [80], [60], [70], [60], [75], [85]]
    Output: [None, 1, 1, 1, 2, 1, 4, 6]

Example 2:
    Input: ["StockSpanner", "next", "next", "next", "next", "next"]
           [[], [31], [41], [48], [59], [79]]
    Output: [None, 1, 2, 3, 4, 5]

Example 3:
    Input: ["StockSpanner", "next", "next", "next", "next", "next"]
           [[], [90], [80], [70], [60], [50]]
    Output: [None, 1, 1, 1, 1, 1]

Constraints:
- 1 <= price <= 10^5
- At most 10^4 calls will be made to next.
"""


class StockSpanner:

    def __init__(self):
        # TODO: Initialize data structure(s) for tracking prices and spans
        pass

    def next(self, price: int) -> int:
        # TODO: Implement algorithm to determine stock span for current price
        pass


if __name__ == '__main__':
    # Test Case 1
    spanner1 = StockSpanner()
    prices1 = [100, 80, 60, 70, 60, 75, 85]
    results1 = [spanner1.next(p) for p in prices1]
    print(f"Test 1 Results: {results1}")
    # Expected: [1, 1, 1, 2, 1, 4, 6]

    # Test Case 2
    spanner2 = StockSpanner()
    prices2 = [31, 41, 48, 59, 79]
    results2 = [spanner2.next(p) for p in prices2]
    print(f"Test 2 Results: {results2}")
    # Expected: [1, 2, 3, 4, 5]

    # Test Case 3
    spanner3 = StockSpanner()
    prices3 = [90, 80, 70, 60, 50]
    results3 = [spanner3.next(p) for p in prices3]
    print(f"Test 3 Results: {results3}")
    # Expected: [1, 1, 1, 1, 1]
