#if left + right < target then increase left 
#if left + right > target then decrease right



class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while(left < right):       
            index1 = numbers[left] 
            index2 = numbers[right] 
            if index1 + index2 == target:
                return [left + 1, right + 1]
            if index1 + index2 < target:
                left = left + 1
            else:
                right = right - 1
        
        #return [left, right]