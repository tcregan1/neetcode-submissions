class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
      
               int bigIndex = nums.size() - 1;
               bool found = false;
               int smallIndex = 0;
               vector<int> nums2 = nums;
               sort(nums.begin(), nums.end());
               while(smallIndex < bigIndex){
                    int x = nums[bigIndex] + nums[smallIndex];
                    if(x == target)
                    {
                        break;
                    }
                    else if(x < target)
                    {
                        smallIndex++;
                    }
                    else{
                        bigIndex--;
                    }
               };
               int val1 = nums[smallIndex];
               int val2 = nums[bigIndex];
               int idx1 = -1, idx2 = -1;
               for(int i = 0; i < nums2.size(); i++)
               {
                    if(nums2[i] == val1 && idx1 == -1)
                    {
                        idx1 = i;
                    }
                    else if(nums2[i] == val2 && idx2 == -1)
                    {
                        idx2 = i;
                    }
               }
               if(idx1 > idx2) swap(idx1, idx2);
               return vector<int>{idx1, idx2};
    }
};