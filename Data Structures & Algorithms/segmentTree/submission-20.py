class Node:
    def __init__(self, L: int, R: int, total: int):
        self.L = L
        self.R = R
        self.total = total
        self.left = None
        self.right = None

class SegmentTree:    
    def __init__(self, nums: List[int]):
        self.tree = self.build(nums, 0, len(nums) - 1)
    
    def build(self, nums: List[int], L: int, R: int):
        if L == R:
            return Node(L, R, nums[L])
        
        root = Node(L, R, 0)
        M = (L + R) // 2
        root.left = self.build(nums, L, M)
        root.right = self.build(nums, M + 1, R)
        root.total = root.left.total + root.right.total

        return root
    
    def update(self, index: int, val: int) -> None:
        def dfs(node: Node) -> None:
            if node.L == index and node.R == index:
                node.total = val
                return
            
            M = (node.L + node.R) // 2
        
            if index <= M:
                dfs(node.left)
            else:
                dfs(node.right)
        
            node.total = node.left.total + node.right.total
        
        dfs(self.tree)

    
    def query(self, L: int, R: int) -> int:
        def searchQuery(node: Node, L: int, R: int) -> int:
            if node.L == L and node.R == R:
                return node.total
            
            M = (node.L + node.R) // 2
            
            if L > M:
                return searchQuery(node.right, L, R)
            elif R <= M:
                return searchQuery(node.left, L, R)
            else:
                return searchQuery(node.left, L, M) + searchQuery(node.right, M + 1, R)
        
        return searchQuery(self.tree, L, R)
