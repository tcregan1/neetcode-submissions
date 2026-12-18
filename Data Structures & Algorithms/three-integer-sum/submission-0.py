#2 loops
# return when all add up to 0 and all the indicies are all distinct
# no duplicate triplets

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        left = 0
        
        res = []
        while left < len(nums) - 2:
            if left > 0 and nums[left] == nums[left - 1]:
                left += 1
                continue
            val1 = nums[left]
            mid = left + 1
            right = len(nums) -1
            while mid < right:
                val2 = nums[mid]
                val3 = nums[right]
                curSum = val1 + val2 + val3
                if curSum == 0:
                    res.append([val1, val2, val3])
                    while mid < right and nums[mid] == nums[mid + 1]:
                        mid += 1
                        
                    while mid < right and nums[right] == nums[right - 1]:
                        right -= 1
                    mid += 1
                    right -= 1 

                
                elif curSum < 0:
                    mid += 1
                else:
                    right -= 1
            left += 1
            
        return res

        