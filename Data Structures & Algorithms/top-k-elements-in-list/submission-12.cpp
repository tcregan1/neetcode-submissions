class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
           vector<vector<int>> buckets(nums.size() + 1);
            unordered_map<int, int> countPerNumber;
            vector<int> result;
            for(int i = 0; i < nums.size(); i++)
            {
                countPerNumber[nums[i]]++;
            }
            for(auto& pair : countPerNumber)
            {
                buckets[pair.second].push_back(pair.first);
            }
           
            for(int i = nums.size(); i > 0; i--)
            {
                // already skips empty buckets
                for(int num : buckets[i])
                {
                    result.push_back(num);
                    if(result.size() == k)
                    {
                        return result;
                    }
                }
            }
            return vector<int>(-1);
    }
};
