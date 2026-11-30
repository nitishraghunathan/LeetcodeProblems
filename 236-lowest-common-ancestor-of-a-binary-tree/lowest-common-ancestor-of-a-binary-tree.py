# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def recursion(root, p, q):
            if not root:
                return None
            if root.val == p.val:
                return p
            if root.val == q.val:
                return q
            left = recursion(root.left, p,q)
            right = recursion(root.right,p,q)
            if left and right:
                return root
            elif left:
                return left
            else:
                return right
        return recursion(root, p, q)

        