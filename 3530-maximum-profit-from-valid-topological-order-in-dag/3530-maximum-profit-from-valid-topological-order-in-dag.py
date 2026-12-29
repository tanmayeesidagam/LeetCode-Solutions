from typing import List
from array import array

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        size = 1 << n
        dp = array('i', [-1]) * size
        dp[0] = 0

        for mask in range(size):
            if dp[mask] == -1:
                continue

            pos = mask.bit_count() + 1

            for i in range(n):
                if (mask & (1 << i)) == 0:
                    if (pre[i] & mask) == pre[i]:
                        newMask = mask | (1 << i)

                        profit = dp[mask] + score[i] * pos

                        dp[newMask] = max(dp[newMask], profit)

        return dp[size - 1]
        