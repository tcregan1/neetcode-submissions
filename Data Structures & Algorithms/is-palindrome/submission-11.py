class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join(c.lower() for c in s if c.isalnum())
        s = s.lower()
        right = len(s) - 1
        left = 0
        if(len(s) == 0):
            return True

        while(left < right):
            if(s[left] != s[right]):
                return False
            left = left + 1
            right = right - 1
        return True            