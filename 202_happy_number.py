class Solution:
    def isHappy(self, n: int, lim=50) -> bool:
        if n == 1:
            return True
        if lim == 0:
            return False
        return self.isHappy(sum(map(lambda x: int(x) ** 2, str(n))), lim - 1)
