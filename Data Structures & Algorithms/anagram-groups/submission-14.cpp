#include <vector>
#include <set>
#include <iostream>
#include <unordered_map>
#include <algorithm>

class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
      unordered_map<string, vector<string>> anagaramMap;
            for(int i = 0; i < strs.size(); i++)
            {
                string wordPreSort = strs[i];
                sort(strs[i].begin(), strs[i].end());
                vector<string> v = anagaramMap[strs[i]];
                v.push_back(wordPreSort);
                anagaramMap.insert_or_assign(strs[i], v);
            }
            vector<vector<string>> result;
            for(auto& pair : anagaramMap)
            {
                result.push_back(pair.second);
            }
            return result;
    }
};
