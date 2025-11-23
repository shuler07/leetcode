class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        need = []
        for j in range(len(nums)):
            try:
                return [need.index(nums[j]), j]
            except ValueError:
                need.append(target - nums[j])