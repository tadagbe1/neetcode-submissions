# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = collections.deque()
        if not root:
            return []
        q.append(root)
        liste = [[root.val]]
        while (len(q)):
            n = len(q)
            t = []
            for _ in range(n):
                elt = q.popleft()
                if elt.left:
                    q.append(elt.left)
                    t.append(elt.left.val)
                if elt.right:
                    q.append(elt.right)
                    t.append(elt.right.val)
            if len(t) > 0:
                liste.append(t)
        return liste
