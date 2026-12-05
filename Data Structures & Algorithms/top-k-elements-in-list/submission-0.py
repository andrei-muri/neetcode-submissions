from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        size = len(nums)
        freq_map = Counter(nums)
        
        buckets = [[] for _ in range(len(nums) + 1)]
        
        for key, value in freq_map.items():
            buckets[value].append(key)
        
        result = []

        for i in range(size, 0, -1):
            if k == 0:
                break
            for element in buckets[i]:
                if k == 0:
                    break
                result.append(element)
                k = k - 1
        return result