class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for x in strs:
            res = "".join([res, x])
            res = "".join([res, '☺'])
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        currentString = ""
        for c in s:
            if c!= '☺':
                currentString = "".join([currentString, c])
            if c == '☺':
                res.append(currentString)
                currentString = ""
            
        return res
                

    