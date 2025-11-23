class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        a = set(range(1, len(nums) + 1))
        for num in nums:
            a.discard(num)
        return list(a)