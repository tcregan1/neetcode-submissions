class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
                     
            vector<int> result;
            vector<vector<int>> bucket(nums.size() + 1);
            unordered_map<int, int> indexCount;
            for(int i = 0; i < nums.size(); i++)
            {
                indexCount[nums[i]]++;
            }
            for(auto& pair: indexCount)
            {
                bucket[pair.second].push_back(pair.first);
            }
            
            for(int i = bucket.size() -1; i > 0; i--)
            {
                for(int x = 0; x < bucket[i].size(); x++)
                {
                    k--;
                    result.push_back(bucket[i][x]);
                    if(k == 0)
                    {
                        return result;
                    }
                }
            }
            
            return result;
    }
};
