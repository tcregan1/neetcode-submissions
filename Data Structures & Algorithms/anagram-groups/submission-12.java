class Solution {

    //The solution to this problem is to create a Hashmap contataing our key as the sorted word according to alphabetical order and the the value   is  a list of the words that match the anagram
    public List<List<String>> groupAnagrams(String[] strs)
    {
        Map<String, List<String>> map = new HashMap<>();
        for(int i = 0; i < strs.length; i++)
        {
            String word = strs[i];
            char[] words = word.toCharArray();
            Arrays.sort(words);
            String sortedWord = new String(words);
            if(map.containsKey(sortedWord))
            {
                map.get(sortedWord).add(word);
            }
            else{
                map.computeIfAbsent(sortedWord, k -> new ArrayList<>()).add(word);
            }
        }
        return new ArrayList<>(map.values());
    }
}
