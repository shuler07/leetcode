from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            _s = ''.join(sorted(s))
            res[_s].append(s)
        return list(res.values())