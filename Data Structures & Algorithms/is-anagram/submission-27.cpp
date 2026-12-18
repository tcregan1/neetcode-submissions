#include <vector>

class Solution {
public:
    bool isAnagram(string s, string t) {
        vector<int> alphabet(26, 0);
            if(s.size() != t.size()){return false;}
            for(int i = 0; i < s.size(); i++)
            {
                int indexA = s[i] - 'a';
                alphabet[indexA]++;
                int indexB = t[i] - 'a';
                alphabet[indexB]--;
            }
            for(int i = 0; i < 26; i++)
            {
                if(alphabet[i] != 0){return false;}
            }
            return true;
    }
};
