from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        buckets = [[] for i in range(len(nums)+1)]
        for key,val in freq.items():
            buckets[val].append(key)
        result = []
        for num in range(len(buckets)-1,0,-1):
            for bof in buckets[num]:
                result.append(bof)
                if len(result) == k:
                    return result
        