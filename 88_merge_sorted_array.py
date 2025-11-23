class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        curM, curN = m - 1, n - 1
        while curN >= 0:
            ind = curM + curN + 1
            val1, val2 = nums1[curM] if curM >= 0 else -10 ** 9, nums2[curN]
            if val1 <= val2:
                nums1[ind] = val2
                curN -= 1
            else:
                nums1[ind] = val1
                nums1[curM] = val2
                curM -= 1
        else:
            if m != 1 and n != 0:
                while curM >= 0 and nums1[curM] > nums1[curM + 1]:
                    nums1[curM], nums1[curM + 1], nums1[curM + 1], nums1[curM]
                    curM -= 1