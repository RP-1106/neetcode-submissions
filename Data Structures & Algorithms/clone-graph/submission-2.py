"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        def dfs(node):
            if node in hashmap:
                return hashmap[node]
            copy = Node(node.val)
            hashmap[node] = copy

            for nei in node.neighbors:
                item = dfs(nei)
                copy.neighbors.append(item)
            return copy

        hashmap = {}
        if node:
            return dfs(node)
        else:
            return None