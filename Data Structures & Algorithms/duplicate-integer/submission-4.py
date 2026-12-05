class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicate_dict = dict()
        for val in nums:
            if val not in duplicate_dict:
                duplicate_dict[val] = 1
            else:
                return True
        
        return False