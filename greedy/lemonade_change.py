from typing import List

class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        """
        At a lemonade stand, each lemonade costs $5. Customers are standing in a queue 
        to buy from you and order one at a time (in the order specified by bills). 
        Each customer will only buy one lemonade and pay with either a $5, $10, or $20 bill. 
        You must provide the correct change to each customer so that the net transaction 
        is that the customer pays $5.

        Return True if you can provide every customer with the correct change, or False otherwise.

        Examples:
        1. Input: bills = [5,5,5,10,20] -> Output: True
        2. Input: bills = [5,5,10,10,20] -> Output: False
        3. Input: bills = [5,5,5,20] -> Output: True

        Constraints:
        - 1 <= bills.length <= 10^5
        - bills[i] is either 5, 10, or 20.
        """
        pass


if __name__ == "__main__":
    sol = Solution()
    
    # Test Case 1
    bills1 = [5, 5, 5, 10, 20]
    print(f"Test 1: {sol.lemonadeChange(bills1)} (Expected: True)")
    
    # Test Case 2
    bills2 = [5, 5, 10, 10, 20]
    print(f"Test 2: {sol.lemonadeChange(bills2)} (Expected: False)")
    
    # Test Case 3
    bills3 = [5, 5, 5, 20]
    print(f"Test 3: {sol.lemonadeChange(bills3)} (Expected: True)")
