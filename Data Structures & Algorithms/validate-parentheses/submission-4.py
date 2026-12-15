class Solution:
    def isValid(self, s: str) -> bool:
        if not s:
            return False
        
        valid = {'(': ')', '{': '}', '[': ']'}
        q = []
        for elt in s:
            if elt in valid.keys():
                q.append(elt)
            else:
                if not q:
                    return False
                if valid[q.pop()] != elt:
                    return False
        return not q

            
        