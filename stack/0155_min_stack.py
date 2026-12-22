class MinStack:

    def __init__(self):
        self.minvallst = []
        self.lst = []

    def push(self, val: int) -> None:
        self.minvallst.append(val if len(self.minvallst) == 0 or val < self.minvallst[-1] else self.minvallst[-1])
        self.lst.append(val)

    def pop(self) -> None:
        self.minvallst.pop()
        self.lst.pop()

    def top(self) -> int:
        return self.lst[-1]

    def getMin(self) -> int:
        return self.minvallst[-1]
        

minstack = MinStack()
minstack.push(1)
minstack.push(2)
minstack.push(0)
assert minstack.getMin() == 0
minstack.pop()
assert minstack.top() == 2
assert minstack.getMin() == 1
