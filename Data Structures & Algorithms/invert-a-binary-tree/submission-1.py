# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def helper(r):
            if r is None:
                return
            
            left_node = helper(r.left)
            right_node = helper(r.right)

            r.left, r.right = r.right,r.left
            return r

        return helper(root)