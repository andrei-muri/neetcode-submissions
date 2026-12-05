class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hash_m = {}
        for num in nums:
            hash_m[num] = True
        max_length = 0
        for num in nums:
            if num - 1 not in hash_m:
                seq = num
                length = 1
                while seq + 1 in hash_m:
                    length = length + 1
                    seq = seq + 1
                if length > max_length:
                    max_length = length
        
        return max_length
