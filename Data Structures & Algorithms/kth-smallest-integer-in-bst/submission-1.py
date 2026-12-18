# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root_node: Optional[TreeNode], k: int) -> int:
        self.count = k
        def helper(root):
            if not root or self.count<0:
                return

            left = helper(root.left)

            self.count -=1
            if self.count==0:
                print("found: ",root.val)
                return root
                
            right = helper(root.right)

            if left:
                return left
            if right:
                return right
            return None

        k_smallest_node = helper(root_node)

        return k_smallest_node.val if k_smallest_node else 0
