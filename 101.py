101. Symmetric Tree 

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class SolutionSymmetricTree:
    """
    Solution class for checking if a binary tree is symmetric.
    """
    def isSymmetric(self, root: TreeNode) -> bool:
        """
        Checks if the binary tree rooted at 'root' is symmetric.
        """
        if not root:
            return True
        
        # Start the mirror check from the left and right children of the root.
        return self._is_mirror(root.left, root.right)

    def _is_mirror(self, t1: TreeNode, t2: TreeNode) -> bool:
        """
        Helper function that checks if two trees (rooted at t1 and t2) are mirrors of each other.
        """
        # Base Case 1: Both nodes are null (reached end of a symmetric branch)
        if not t1 and not t2:
            return True
        
        # Base Case 2: Only one of the nodes is null (structure mismatch)
        if not t1 or not t2:
            return False
        
        # Base Case 3: Node values are different
        if t1.val != t2.val:
            return False
        
        # Recursive Step: 
        # 1. Compare the OUTER pair: t1.left with t2.right
        # 2. Compare the INNER pair: t1.right with t2.left
        return (self._is_mirror(t1.left, t2.right) and 
                self._is_mirror(t1.right, t2.left))