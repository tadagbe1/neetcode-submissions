# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        def _quickSort(pairs, s, e):
            def partition(pairs, s, e):
                pivot = pairs[e].key
                l, r = s, s
                while r != e+1:
                    if pairs[r].key < pivot:
                        pairs[l], pairs[r] = pairs[r], pairs[l]
                        l += 1
                    r += 1
                pairs[l], pairs[e] = pairs[e], pairs[l]
                return l
        
            if e-s+1 <= 1:
                return pairs
            pivot_index = partition(pairs, s, e)
            _quickSort(pairs, s, pivot_index-1)
            _quickSort(pairs, pivot_index+1, e)
            return pairs
        return _quickSort(pairs, 0, len(pairs)-1)
    
