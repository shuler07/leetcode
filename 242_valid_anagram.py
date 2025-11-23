from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict1, dict2 = defaultdict(int), defaultdict(int)
        for char in s:
            dict1[char] += 1
        for char in t:
            dict2[char] += 1
        k1, k2 = dict1.keys(), dict2.keys()
        if len(k1) != len(k2):
            return False
        for k in k1:
            if k not in k2 or dict1[k] != dict2[k]:
                return False
        return True