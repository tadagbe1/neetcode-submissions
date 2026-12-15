class Solution:
    def isValid(self, s: str) -> bool:
        corr = {k:v for v, k in zip('({[', ')}]')}
        opened = []
        for elt in s:
            if elt in '({[':
                opened.append(elt)
            elif elt in ')}]':
                if not opened or opened.pop() != corr[elt]:
                    return False
        return not opened

        