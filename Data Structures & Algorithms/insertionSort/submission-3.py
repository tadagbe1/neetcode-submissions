# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        r = [pairs.copy()]
        if not pairs:
            return []
        elif len(pairs) == 0:
            return [[]]
        for i in range(1, len(pairs)):
            k = pairs[i]
            j = i-1
            while j >= 0 and pairs[j].key > k.key:
                #if pairs[j].key > k.key:
                    #pairs[j], pairs[j+1] = pairs[j+1], pairs[j]
                pairs[j+1] = pairs[j]
                j -= 1
            pairs[j+1] = k
            r.append(pairs.copy())
        return r