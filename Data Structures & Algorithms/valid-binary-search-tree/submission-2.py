# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def checkBST(r,min_val,max_val):
            if not r:
                return True

            if r.val>min_val and r.val<max_val:
                return checkBST(r.left,min_val,r.val) and checkBST(r.right,r.val,max_val)

            return False
        return checkBST(root,float("-inf"),float("inf"))
