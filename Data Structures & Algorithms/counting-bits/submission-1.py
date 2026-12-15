class Solution:
    def countBits(self, n: int) -> List[int]:
        # def _countBits(n):
        #     count = 0
        #     while n:
        #         n = n & (n-1)
        #         count += 1
        #     return count
        # counts = [_countBits(i) for i in range(n+1)]
        # return counts

        dp = [0]*(n+1)
        for i in range(1, n+1):
            dp[i] = dp[i>>1] + (i&1)
        return dp

    