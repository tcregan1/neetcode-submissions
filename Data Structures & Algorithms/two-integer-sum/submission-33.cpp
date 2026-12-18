class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
       unordered_map<int, int> indexSum;
            for(int i = 0; i < nums.size(); i++)
            {
                int x = target - nums[i];
                if(indexSum.contains(x)){
                    return vector<int> {indexSum[x], i};
                }
                indexSum.insert_or_assign(nums[i], i);
            }
            return vector<int>{-1,-1};
    }
};