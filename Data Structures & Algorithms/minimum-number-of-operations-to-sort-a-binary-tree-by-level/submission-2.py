# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def minimumOperations(self, root: Optional[TreeNode]) -> int:
        queue = deque([root])
        swaps = 0

        while queue:
            sorted_vals = sorted([node.val for node in queue])
            hashmap = {node.val:i for i,node in enumerate(queue)}

            for i in range(len(queue)):
                if queue[i].val != sorted_vals[i]:
                    swap_index = hashmap[sorted_vals[i]]
                    hashmap[queue[i].val] = swap_index
                    # hashmap[sorted_vals[i]] = i

                    queue[swap_index].val = queue[i].val
                    swaps += 1

            #children use a for loop with range and pop
            for i in range(len(queue)):
                cur_node = queue.popleft()
                if cur_node.left:
                    queue.append(cur_node.left)
                if cur_node.right:
                    queue.append(cur_node.right)
        
        return swaps
                










        