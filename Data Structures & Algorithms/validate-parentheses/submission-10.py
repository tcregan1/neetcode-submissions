class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        oB = ['(', '[', '{']
        cB = [')', ']', '}']

        for i in s:
            if i in cB and stack:
                if i == '}' and stack[-1] == '{':
                    stack.pop()
                elif i == ')' and stack[-1] == '(':
                    stack.pop()
                elif i == ']' and stack[-1] == '[':
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        if len(stack) ==0:
            return True
        else:
            return False



     

        