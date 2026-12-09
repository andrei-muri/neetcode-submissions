class MinStack:

    def __init__(self):
        self.stack = []
        self.minimum = []
    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.minimum) == 0:
            self.minimum.append(val)
        else:
            curr_min = self.minimum[-1]
            if val < curr_min:
                self.minimum.append(val)
            else:
                self.minimum.append(curr_min)

    def pop(self) -> None:
        _ = self.stack.pop()
        _ = self.minimum.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minimum[-1]
