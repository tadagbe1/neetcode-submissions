class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        a, b = nums[-1], nums[-1]
        for i in range(n-2, -1, -1):
            cur = nums[i] if i == n-2 else nums[i] + b
            not_cur = a 
            temp = max(cur, not_cur)
            b = a
            a = temp
        return a

        