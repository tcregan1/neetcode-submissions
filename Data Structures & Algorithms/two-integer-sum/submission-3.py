class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        for x in range(len(nums)):
            for i in range(len(nums)):
                if i == x:
                    break
                if nums[i] + nums[x] == target:
                    return [i,x]
        return -1
