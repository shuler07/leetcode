from collections import defaultdict

class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        c1, c2 = defaultdict(int), defaultdict(int)
        for num in nums1:
            c1[num] += 1
        for num in nums2:
            c2[num] += 1
        res = []
        for k in c1.keys():
            res.extend([k for _ in range(min(c1[k], c2[k]))])
        return res