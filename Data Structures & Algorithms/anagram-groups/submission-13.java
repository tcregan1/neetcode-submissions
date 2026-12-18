class Solution {
    public List<List<String>> groupAnagrams(String[] strs)
    {
        Map<String, List<String>> map = new HashMap<>();

      for (int i = 0; i < strs.length; i++) 
        {
            int[] count = new int[26];
            String word = strs[i];
            for(int x = 0; x < word.length();x++ )
            {
                count[word.charAt(x) - 'a']++;
            }
            String key = Arrays.toString(count);
            if (!map.containsKey(key)) {
            map.put(key, new ArrayList<>());
        }
        map.get(key).add(word);
            
        }

        return new ArrayList<>(map.values());
     
    }
}
