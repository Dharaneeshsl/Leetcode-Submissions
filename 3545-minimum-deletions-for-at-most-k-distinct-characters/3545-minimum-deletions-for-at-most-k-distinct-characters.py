class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        from collections import Counter
        freq = sorted(Counter(s).values(), reverse=True)
        return sum(freq[k:])
