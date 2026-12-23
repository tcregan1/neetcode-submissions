class Solution {
public:
    //hash map where number is key and row is value
    bool isValidSudoku(vector<vector<char>>& board) {
           //nested for loop iterate over rows and columns, have a flag for multiples of 3
        bool flag = false;
        unordered_map<int, set<int>> rows;
        unordered_map<int, set<int>> columns;
        unordered_map<int, set<int>> threeMap;
        //looping over rows and columns
        for(int r =0; r < board.size(); r++)
        {     
            for(int c = 0; c < board[r].size(); c++)
            {
                
                char digit = board[r][c];
                if(digit == '.'){continue;}
                int rt = 0;
                
                int idxThreemap = ((r /3)*3) + (c/3);
                //Check if digit has been seen before in both the row and column independantly
                if(rows[r].count(digit) > 0 || columns[c].count(digit) > 0 || threeMap[idxThreemap].count(digit) > 0)
                {
                    return false;
                }
                rows[r].insert(digit);
                columns[c].insert(digit);
                threeMap[idxThreemap].insert(digit);
            }
        }
        return true;
    }
};
