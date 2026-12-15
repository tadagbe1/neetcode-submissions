# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        if len(pairs) <= 1:
            return pairs

        m = len(pairs) // 2
        left = pairs[:m]
        right = pairs[m:]
        self.mergeSort(left)
        self.mergeSort(right)

        self.merge(pairs, left, right)
        return pairs

    def merge(self, pairs, left, right):
        l, r = 0, 0
        while l < len(left) and r < len(right):
            if left[l].key <= right[r].key:
                pairs[r+l] = left[l]
                l += 1
            else:
                pairs[r+l]= right[r]
                r += 1
        while l < len(left):
            pairs[r+l] = left[l]
            l += 1
        while r < len(right):
            pairs[r+l] = right[r]
            r += 1

#################################################################
# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
# class Solution:
#     def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
#         if len(pairs) <= 1:
#             return pairs

#         m = len(pairs) // 2
#         self.mergeSort(pairs[:m])
#         self.mergeSort(pairs[m:])

#         self.merge(pairs, left, right)
#         return pairs

#     def merge(self, pairs, left, right):
#         l, r = 0, 0
#         while l < len(left) and r < len(right):
#             if left[l].key <= right[r].key:
#                 pairs[r+l] = left[l]
#                 l += 1
#             else:
#                 pairs[r+l]= right[r]
#                 r += 1
#         while l < len(left):
#             pairs[r+l] = left[l]
#             l += 1
#         while r < len(right):
#             pairs[r+l] = right[r]
#             r += 1
            
        






            
        





