# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def minimumOperations(self, root: Optional[TreeNode]) -> int:
        queue = deque([root])
        res = 0

        while queue:
            # sort first
            sorted_vals = sorted([node.val for node in queue])

            for i in range(len(queue)):
                cur_node = queue[i]

                if cur_node.val != sorted_vals[i]:
                    res += 1

            #children use a for loop with range and pop
            for i in range(len(queue)):
                cur_node = queue.popleft()
                if cur_node.left:
                    queue.append(cur_node.left)
                if cur_node.right:
                    queue.append(cur_node.right)
        
        return res//2
                










        