class Solution:
    def countBits(self, n: int) -> List[int]:
        res = [0] * (n + 1)
        n_bits = 0
        nums = [x for x in range(n + 1)]
        for i in nums:
            last_bit = i % 2
            n_bits = res[i // 2] + last_bit
            res[i] = n_bits

        return res