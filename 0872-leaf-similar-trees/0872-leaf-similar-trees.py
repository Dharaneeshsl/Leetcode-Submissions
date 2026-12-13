class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        def dfs(root,arr):
            if not root:
                return
            if not root.left and not root.right:
                arr.append(root.val)
            dfs(root.left,arr)
            dfs(root.right,arr)
        a=[]
        b=[]
        dfs(root1,a)
        dfs(root2,b)
        return a==b