class Solution {
    public boolean isAnagram(String s, String t) {
        if (s.length() != t.length()) return false;

        HashMap<Character, Integer> wordS = new HashMap<>();
        HashMap<Character, Integer> wordT = new HashMap<>();

        for (int i = 0; i < s.length(); i++) {
            char cS = s.charAt(i);
            char cT = t.charAt(i);
            wordS.put(cS, wordS.getOrDefault(cS, 0) + 1);
            wordT.put(cT, wordT.getOrDefault(cT, 0) + 1);
        }

        return wordS.equals(wordT);
    }
}