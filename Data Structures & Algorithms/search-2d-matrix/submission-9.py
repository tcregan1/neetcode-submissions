class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
      
        
        target_row = None
        for row in matrix:
            # If target is within the range of this row
            if row[0] <= target <= row[-1]:
                target_row = row
                break
        
        if not target_row:
            return False
        
        low = 0
        high = len(target_row) - 1

        while low <= high:
            mid = low + (high - low) // 2
            if target_row[mid] == target:
                return True
            elif target_row[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return False