# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def helper(root,p,q):

            if not root:
                return None

            if root.val == p.val or root.val==q.val:
                return root

            left = helper(root.left,p,q)
            right = helper(root.right,p,q)

            if left and right:
                return root
            
            if left:
                return left

            if right:
                return right

            return None

        return helper(root,p,q)