# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def isIdentical(p,q):
            if not p and not q:
                return True

            if not p or not q:
                return False
            print(p.val, q.val)
            return p.val == q.val and isIdentical(p.left,q.left) and isIdentical(p.right,q.right)

        def checkSubTree(s,t):
            if not s and not t:
                return True

            if not s or not t:
                return False
            
            if s.val == t.val:
                res = isIdentical(s,t)
                if res:
                    return True
            return checkSubTree(s.left,t) or checkSubTree(s.right,t)

        return checkSubTree(root,subRoot)
