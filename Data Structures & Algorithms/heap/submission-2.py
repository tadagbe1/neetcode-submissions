class MinHeap:
    
    def __init__(self):
        self.heap = [0]

    def percolate(self, i):
        while(i > 1 and self.heap[i//2] > self.heap[i]):
            self.heap[i//2], self.heap[i] = self.heap[i], self.heap[i//2]
            i = i // 2

    def sift(self, i):
        while 2*i < len(self.heap):
            if 2*i + 1 < len(self.heap) and self.heap[2*i+1] < self.heap[2*i] and self.heap[i] > self.heap[2*i + 1]:
                self.heap[i], self.heap[2*i + 1] = self.heap[2*i + 1], self.heap[i]
                i = 2 * i + 1
            elif self.heap[i] > self.heap[2*i]:
                self.heap[i], self.heap[2*i] = self.heap[2*i], self.heap[i]
                i = 2 * i
            else:
                break
            


    def push(self, val: int) -> None:
        self.heap.append(val)
        i = len(self.heap) - 1
        self.percolate(i)


    def pop(self) -> int:
        if len(self.heap) == 1:
            return -1
        if len(self.heap) == 2:
            return self.heap.pop()
        
        elt = self.heap[1]
        self.heap[1] = self.heap[-1]
        self.heap.pop()
        self.sift(1)
        return elt
        
    def top(self) -> int:
        if len(self.heap) == 1:
            return -1
        return self.heap[1]
        
    def heapify(self, nums: List[int]) -> None:
        nums = [0] + nums
        self.heap = nums
        if len(self.heap) == 1:
            return 
        self.heap = nums
        cur = (len(self.heap) - 1) // 2
        while cur > 0:
            self.sift(cur)
            cur -= 1

        
        