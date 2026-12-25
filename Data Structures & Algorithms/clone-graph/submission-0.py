"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        res = dict()
        q = deque()
        visited = set()
        visited.add(node)
        res[node.val] = Node(node.val, None)
        q.append(node)
        while q:
            elt = q.popleft()
            if elt.val not in res:
                res[elt.val] = Node(elt.val, None)
            for ngb in elt.neighbors:
                if ngb not in visited:
                    q.append(ngb)
                    visited.add(ngb)
                if ngb.val not in res:
                    res[ngb.val] = Node(ngb.val, None)
                res[elt.val].neighbors.append(res[ngb.val])
        return res[1]