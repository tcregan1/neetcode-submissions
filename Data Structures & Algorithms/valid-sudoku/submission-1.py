class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        size = 9
        
        # --- 1. Check Rows ---
        for row in range(size):
            rowSeen = set() # Reset set for each new row
            for col in range(size):
                element = board[row][col]
                
                if element == ".":
                    continue
                
                if element in rowSeen:
                    return False 
                rowSeen.add(element)

        # --- 2. Check Columns ---
        for col in range(size): # Outer loop controls the column index
            colSeen = set() # Reset set for each new column
            for row in range(size): # Inner loop moves down the column
                element = board[row][col]
                
                if element == ".":
                    continue
                    
                if element in colSeen:
                    return False
                colSeen.add(element)

        # --- 3. Check 3x3 Sub-boxes ---
        # i_start/j_start step by 3 to define the top-left corner of each box
        for i_start in range(0, size, 3):
            for j_start in range(0, size, 3):
                boxSeen = set() # Reset set for each new 3x3 box
                
                # Inner loops iterate over the 3x3 cells within the box
                for i in range(i_start, i_start + 3):
                    for j in range(j_start, j_start + 3):
                        element = board[i][j]
                        
                        if element == ".":
                            continue
                            
                        if element in boxSeen:
                            return False
                        boxSeen.add(element)
                            
        # If all checks pass
        return True