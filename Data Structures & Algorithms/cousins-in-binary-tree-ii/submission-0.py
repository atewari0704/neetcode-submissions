# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def replaceValueInTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # cousins are in the same level but do not share the same parent 

        queue = deque([(root,0)])

        level_sum = 0
        next_level_sum = 0

        while queue:
            level_sum = next_level_sum

            next_level_sum = 0

            # get the level's sum
            for i in range(len(queue)):
                #updating value of cur node
                node,sib_sum = queue.popleft()
                node.val = level_sum - sib_sum

                kids_sum = 0
                if node.left and node.right:
                    kids_sum += node.left.val + node.right.val
                    queue.append((node.left,kids_sum))
                    queue.append((node.right,kids_sum))

                elif node.left:
                    kids_sum += node.left.val 
                    queue.append((node.left,kids_sum))
                
                elif node.right:
                    kids_sum += node.right.val 
                    queue.append((node.right,kids_sum))
                
                next_level_sum += kids_sum
            


            # manipulate each node value

            # add children to queue
        
        return root
    



        