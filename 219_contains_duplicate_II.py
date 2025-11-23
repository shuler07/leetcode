class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        been = dict()
        for i in range(len(nums)):
            num = nums[i]
            if num in been:
                if i - been[num] <= k:
                    return True
            been[num] = i
        return False