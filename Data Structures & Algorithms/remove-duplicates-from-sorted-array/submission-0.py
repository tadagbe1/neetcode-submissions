class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 0
        if not nums:
            return k
        for num in nums:
            if num > nums[k]:
                k += 1
                nums[k] = num
        return k+1