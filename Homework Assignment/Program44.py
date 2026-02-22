class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        results = []

        def backtrack(remain, stack, start):
            if remain == 0:
                results.append(list(stack))
                return
            if remain < 0:
                return

            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i-1]:
                    continue
                
                stack.append(candidates[i])
                backtrack(remain - candidates[i], stack, i + 1)
                stack.pop()

        backtrack(target, [], 0)
        return results

    def jump(self, nums: list[int]) -> int:
        jumps = 0
        current_jump_end = 0
        farthest = 0
        
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            
            if i == current_jump_end:
                jumps += 1
                current_jump_end = farthest
                
        return jumps