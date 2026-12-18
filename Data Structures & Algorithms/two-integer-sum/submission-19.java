class Solution {
    public int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> found = new HashMap<>();

        for (int i = 0; i < nums.length; i++) {
            int valueNeeded = target - nums[i];
            if (found.containsKey(valueNeeded)) {
                return new int[]{found.get(valueNeeded), i};
            }
            found.put(nums[i], i);
        }

        return new int[]{}; // problem guarantees a solution, so never reached
    }
}