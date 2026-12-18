class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        return

    def pop(self) -> None:
        if self.stack:
            self.stack.pop()
        return

    def top(self) -> int:
        if self.stack:
            t = self.stack[-1]
            return t
        else:
            return -1

    def getMin(self) -> int:
        minStack = self.stack[:]
        if not minStack:
            return -1
        x = minStack[-1]
        minStack.pop()
        while len(minStack) != 0:
            x = min(x, minStack[-1])
            minStack.pop()
        return x


        
