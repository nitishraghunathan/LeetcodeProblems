# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        pre_index = [0]
        def recursion(preorder, inorder, left, right):
            if left > right:
                return None
            root = TreeNode(preorder[pre_index[0]])
            mid = inorder.index(preorder[pre_index[0]])
            pre_index[0] +=1
            root.left = recursion(preorder, inorder, left, mid-1)
            root.right = recursion(preorder, inorder, mid+1, right)
            return root
        return recursion(preorder, inorder, 0, len(preorder)-1)
        