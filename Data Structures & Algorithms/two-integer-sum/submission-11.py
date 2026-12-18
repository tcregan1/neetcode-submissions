class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hashmap = {} #val : index
        for val,index in enumerate(nums):
            diff = target - index
            if diff in hashmap:
                return [hashmap[diff], val]
            hashmap[index] = val
        return [0,0]