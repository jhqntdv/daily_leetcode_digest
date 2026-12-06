from typing import List

class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        """
        Determine if an undirected graph is bipartite.
        
        A graph is bipartite if the nodes can be partitioned into two independent sets A and B 
        such that every edge in the graph connects a node in set A and a node in set B.
        
        Args:
            graph: Adjacency list where graph[u] is a list of nodes adjacent to node u.
            
        Returns:
            bool: True if the graph is bipartite, False otherwise.
        """
        # Write your code here
        pass

if __name__ == '__main__':
    sol = Solution()
    
    # Test Case 1
    graph1 = [[1,2,3],[0,2],[0,1,3],[0,2]]
    res1 = sol.isBipartite(graph1)
    print(f"Test Case 1: graph = {graph1}")
    print(f"Output: {res1} | Expected: False\n")
    
    # Test Case 2
    graph2 = [[1,3],[0,2],[1,3],[0,2]]
    res2 = sol.isBipartite(graph2)
    print(f"Test Case 2: graph = {graph2}")
    print(f"Output: {res2} | Expected: True\n")
    
    # Test Case 3
    graph3 = [[],[2,4],[1,4],[4],[1,2,3]]
    res3 = sol.isBipartite(graph3)
    print(f"Test Case 3: graph = {graph3}")
    print(f"Output: {res3} | Expected: False")
