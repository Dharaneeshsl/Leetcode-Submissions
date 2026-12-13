# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from queue import Queue
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res=[]
        if not root:
            return []
        q=Queue()
        q.put(root)
        while not q.empty():
            size=q.qsize()
            for i in range(size):
                x=q.get()
                if i==size-1:
                    res.append(x.val)
                if x.left:
                    q.put(x.left)
                if x.right:
                    q.put(x.right)
        return res


        