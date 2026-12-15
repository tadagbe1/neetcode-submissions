class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


class LinkedList:
    
    def __init__(self):
        self.head = None
    
    def get(self, index: int) -> int:
        curr = self.head
        while(curr and index!=0):
            curr = curr.next
            index -= 1
        if index == 0 and curr:
            return curr.val
        return -1     

    def insertHead(self, val: int) -> None:
        node = Node(val)
        node.next = self.head
        self.head = node

    def insertTail(self, val: int) -> None:
        if not self.head:
            self.head = Node(val)
            return 
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = Node(val)

    def remove(self, index: int) -> bool:
        if index == 0:
            if self.head:
                self.head = self.head.next  
                return True
            else:
                return False

        curr = self.head
        while (curr.next and index-1 != 0):
            curr = curr.next
            index -= 1
        if curr.next and index-1 == 0:
            p = curr.next
            curr.next = p.next
            p.next = None
            return True
        return False

    def getValues(self) -> List[int]:
        liste = []
        curr = self.head
        while curr:
            liste.append(curr.val)
            curr = curr.next
        return liste
        
