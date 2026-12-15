class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if not nums:
            return False

        dico = dict()
        for num in nums:
            if dico.get(num, 0) > 0:
                return True
            else:
                dico[num] = dico.get(num, 0) + 1
        return False