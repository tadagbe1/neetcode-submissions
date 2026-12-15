class MinStack:

    def __init__(self):
        self.main_stack=[]
        self.ordered_stack = []

    def push(self, val: int) -> None:
        self.main_stack.append(val)
        if not self.ordered_stack:
            self.ordered_stack.append(val)
        else:
            for i in range(len(self.ordered_stack)):
                if val < self.ordered_stack[i]:
                    continue
                else:
                   self.ordered_stack.insert(i, val)
                   return
            self.ordered_stack.append(val)
            

    def pop(self) -> None:
        val = self.main_stack.pop()
        for i in range(len(self.ordered_stack)):
            if self.ordered_stack[i] == val:
                self.ordered_stack.pop(i)
                return


    def top(self) -> int:
        return self.main_stack[-1]
        

    def getMin(self) -> int:
        return self.ordered_stack[-1]
        
