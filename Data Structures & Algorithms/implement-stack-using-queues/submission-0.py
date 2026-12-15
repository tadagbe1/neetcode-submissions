class MyStack:

    def __init__(self):
        self.q1 = []
        self.q2 = []

    def push(self, x: int) -> None:
        self.q1.append(x)

    def pop(self) -> int:
        for elt in range(len(self.q1)-1):
            x = self.q1.pop(0)
            self.q2.append(x)  
        for elt in range(len(self.q2)):
            x = self.q2.pop(0)
            self.q1.append(x)
        x = self.q1.pop(0)
        return x


    def top(self) -> int:
        return self.q1[-1]
        

    def empty(self) -> bool:
        return len(self.q1) == 0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()