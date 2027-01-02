class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            right_bit = (n >> i) & 1
            if right_bit == 1:
                res |= (1 << (31 - i))
        
        return res