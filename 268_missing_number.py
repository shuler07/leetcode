class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        s = sum(nums)
        real_s = len(nums) * (len(nums) + 1) // 2
        return real_s - s