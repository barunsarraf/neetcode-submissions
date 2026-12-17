# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        def getHeight(r,h):
            if not r:
                return h
            
            left_height = getHeight(r.left,h+1)
            right_height = getHeight(r.right,h+1)

            return max(left_height,right_height)
        return getHeight(root,0)
