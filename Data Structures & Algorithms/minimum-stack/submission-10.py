class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)


        if  not self.minStack or val <= self.minStack[-1]:
            self.minStack.append(val)
        return

    def pop(self) -> None:

        if self.stack:
            if self.stack[-1] == self.minStack[-1]:
                self.minStack.pop()
            self.stack.pop()
        return

    def top(self) -> int:
        if self.stack:
            t = self.stack[-1]
            return t
        else:
            return -1

    def getMin(self) -> int:
        return self.minStack[-1]


        
