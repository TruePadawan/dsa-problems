"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        self.refs = {}
        self.visited_nodes = set()
        if node is not None:
            self.dfs(node)
        return self.refs[node] if node is not None else None
    
    def dfs(self, node):
        clone = Node(node.val, [])
        self.refs[node] = clone
        self.visited_nodes.add(node)

        for neighbor in node.neighbors:
            if neighbor not in self.visited_nodes:
                self.dfs(neighbor)
            clone.neighbors.append(self.refs[neighbor])
