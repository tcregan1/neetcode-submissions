class Solution {
public:
    bool hasDuplicate(vector<int>& nums)
    {
        set<int> newNums;
        for(int num : nums)
        {
            newNums.insert(num);
        }
        if(newNums.size() < nums.size())
        {
            return true;
        }
        return false;
    }
};