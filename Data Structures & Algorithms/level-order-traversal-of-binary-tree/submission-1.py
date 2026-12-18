# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        self.res = dict()
        def helper(r,level):
            if not r:
                return

            if level in self.res:
                self.res[level].append(r.val)
            else:
                self.res[level] = [r.val]

            helper(r.left,level+1)
            helper(r.right,level+1)
        helper(root,0)
        return(list(self.res.values()))

            