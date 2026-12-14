class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n = len(word1)
        m = len(word2)

        dp = [[-1] * (m + 1) for _ in range(n + 1)]

        def helper(i, j):
            if i == n:
                return m - j
            if j == m:
                return n - i

            if dp[i][j] != -1:
                return dp[i][j]

            if word1[i] == word2[j]:
                dp[i][j] = helper(i + 1, j + 1)
            else:
                dp[i][j] = 1 + min(
                    helper(i + 1, j + 1),  # replace
                    helper(i + 1, j),      # delete
                    helper(i, j + 1)       # insert
                )

            return dp[i][j]

        return helper(0, 0)