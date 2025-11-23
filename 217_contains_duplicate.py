class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        been = set()
        for num in nums:
            if num in been:
                return True
            been.add(num)
        return False