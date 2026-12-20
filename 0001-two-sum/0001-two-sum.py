# class Solution:
#     def twoSum(self, nums, target):
#         n = len(nums)
#         for i in range(n):
#             for j in range(i + 1, n):
#                 if nums[i] + nums[j] == target:
#                     return [i, j]
# O(N^2)

class Solution:
    def twoSum(self, nums, target):
        seen = {}

        for i, num, in enumerate(nums):
            complement = target - num

            if complement in seen:
                return [seen[complement], i]
            else:
                seen[num] = i
            
        return false

    

            
                

