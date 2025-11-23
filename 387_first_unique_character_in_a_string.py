from collections import defaultdict

class Solution:
    def firstUniqChar(self, s: str) -> int:
        a = defaultdict(int)
        for char in s:
            a[char] += 1
        try:
            return min([s.index(char) for char in a.keys() if a[char] == 1])
        except ValueError:
            return -1