# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        #      1
        #   2     3
        #     5 6
        res = []
        bfs = [(root, 0)]

        
        while bfs:
            curr, level = bfs.pop(0)
            if len(res) == level:
                res.append((curr.val, level))
            res[level] = curr.val
            if curr.left:
                bfs.append((curr.left, level+1))
            if curr.right:
                bfs.append((curr.right, level+1))
        
        return res
            
                

    

        return res