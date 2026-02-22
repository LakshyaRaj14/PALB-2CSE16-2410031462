class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        low, high = 0, len(nums) - 1
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return low

    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        results = []

        def backtrack(remain, stack, start):
            if remain == 0:
                results.append(list(stack))
                return
            elif remain < 0:
                return

            for i in range(start, len(candidates)):
                stack.append(candidates[i])
                backtrack(remain - candidates[i], stack, i)
                stack.pop()

        backtrack(target, [], 0)
        return results