class Solution:
    def countBits(self, n: int) -> List[int]:
        def _countBits(n):
            count = 0
            while n:
                n = n & (n-1)
                count += 1
            return count
        counts = [_countBits(i) for i in range(n+1)]
        return counts

    