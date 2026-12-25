"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
from collections import deque

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        clones_map = {
            node: Node(node.val)
        }
        queue = deque([node])

        while queue:
            curr = queue.popleft()
            for nbr in curr.neighbors:
                if nbr not in clones_map:
                    clones_map[nbr] = Node(nbr.val)
                    queue.append(nbr)
                clones_map[curr].neighbors.append(clones_map[nbr])

        return clones_map[node]
