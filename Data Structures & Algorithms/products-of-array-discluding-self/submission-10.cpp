class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) 
    {
    vector<int> result(nums.size(), 1);
        int leftRunningTotal = 1;
        int rightRunningTotal = 1;
        //loop from left hand side up to index
        for(int i = 0; i < nums.size(); i++)
        {   
            result[i] = leftRunningTotal;
            leftRunningTotal = leftRunningTotal * nums[i];          
        }
       
        //loop from right hand size down to index
        for(int i = nums.size() - 1; i >= 0; i--)
        {   
            result[i] = rightRunningTotal * result[i];
            rightRunningTotal = rightRunningTotal * nums[i];
        }
        return result;
    }
};
