class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        while n is not 0:
            if n & 1 == 1:
                count += 1
            n >>= 1
        
        return count
