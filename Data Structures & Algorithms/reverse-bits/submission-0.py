class Solution:
    def reverseBits(self, n: int) -> int:
        r = 0
        i = 0
        while n:
            r += (n&1) * (2**(31-i))
            i += 1
            n = n >> 1
        return r

    