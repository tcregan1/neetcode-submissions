#Inital Thoughts

## loop through nums twice each time keeping
## a running total of the mutiplication and in the outer loop append to a list that is returned
## add all values to hash map that arent current index, have index as the key and values as the pairs
##

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        postfix = 1
        for i in range(len(nums) -1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
       
        return res
        