class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i,n in enumerate(nums):
            if n in seen and n+n == target:
                return [seen[n],i]
            if target - n in seen:
                return [seen[target - n],i]
            seen[n] = i
        return []