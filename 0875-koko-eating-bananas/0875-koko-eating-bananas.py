import math
class Solution:
    def minEatingSpeed(self, piles, h):
        def time(speed):
            hours = 0
            for x in piles:
                hours += math.ceil(x / speed)
            return hours <= h

        left = 1
        right = max(piles)
        while left < right:
            mid = (left + right) // 2
            if time(mid):
                right = mid
            else:
                left = mid + 1

        return left