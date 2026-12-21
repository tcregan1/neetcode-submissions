class Solution {
public:

    string encode(vector<string>& strs)
        {
            string encoded_string;
            for(const std::string& w : strs)
            {
                int size = w.size();
                encoded_string += std::to_string(size) + "#" + w;
            }
            return encoded_string;
        }
        vector<string> decode(string s)
        {
            vector<string> decoded_strs;
            int i = 0;
            while(i < s.size())
            {
                int j = i;
                while(s[j] != '#')
                {
                    j++;
                }
                int count = std::stoi(s.substr(i,j -i));
                string a = s.substr(j+1, count);
                decoded_strs.push_back(a);
                i = j + count + 1;
            }
            return decoded_strs;
        }
};
