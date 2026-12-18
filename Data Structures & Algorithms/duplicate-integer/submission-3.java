

class Solution {
    public boolean hasDuplicate(int[] nums) {
        HashSet<Integer> values = new HashSet<>();

        for (int num : nums) {
            if (values.contains(num)) {
                return true; // duplicate found
            }

            values.add(num);
        }

        return false; // no duplicates
    }
}