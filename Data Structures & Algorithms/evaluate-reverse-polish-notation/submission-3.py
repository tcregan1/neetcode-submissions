class Solution:
    def applyOp(self, op, b, a):
    # Note: 'b' and 'a' are often used because the numbers are popped in reverse order
        if op == '+': return a + b
        if op == '-': return a - b
        if op == '*': return a * b
        if op == '/': 
        # Integer division with truncation toward zero is often required for these problems
        # '//' is floor division, which rounds toward negative infinity.
        # The correct way to get truncation toward zero (like in C/C++) is more complex:
            return int(a / b) # This performs floating point division then truncates to zero
    
    def evalRPN(self, tokens: List[str]) -> int:
        numStack = []
        operators = {'+', '-', '*', '/'}
        for i in tokens:
            if i in operators:
                num1 = numStack.pop()
                num2 = numStack.pop()
                res = self.applyOp(i, num1, num2)
                numStack.append(res)
            else:
                numStack.append(int(i))

        return numStack[-1]