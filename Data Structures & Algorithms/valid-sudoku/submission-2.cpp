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
                if(r == 0 || r == 1 || r == 2){rt = 0;}
                if(r == 3 || r == 4 || r == 5){rt = 3;}
                if(r == 6 || r == 7 || r == 8){rt = 6;}
                int idxThreemap = rt + (c/3);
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
