class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        results = []
        
        def backtrack(current_path):
            if len(current_path) == len(nums):
                results.append(list(current_path))
                return
            
            for num in nums:
                if num in current_path:
                    continue
                
                current_path.append(num)
                backtrack(current_path)
                current_path.pop()
        
        backtrack([])
        return results