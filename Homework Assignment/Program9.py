def two_sum(nums, target):
    num_map = {}
    
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_map:
            return [num_map[complement], i]
        num_map[num] = i

nums2 = [2, 7, 11, 15]
target2 = 9
print(two_sum(nums2, target2))