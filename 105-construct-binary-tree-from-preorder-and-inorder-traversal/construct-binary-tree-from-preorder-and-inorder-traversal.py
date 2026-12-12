# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        pre_index = [0]
        def recursion(left, right):
            if left > right:
                return None
            val = preorder[pre_index[0]]
            root = TreeNode(val)
            index= inorder.index(val)
            pre_index[0] +=1
            root.left = recursion(left, index-1)
            root.right = recursion(index+1, right)
            return root
        return recursion(0,len(preorder)-1)
        