class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hashmap = {} #val : index
        for x,i in enumerate(nums):
            diff = target - i
            if diff in hashmap:
                return [hashmap[diff], x]
            hashmap[i] = x
        return [0,0]