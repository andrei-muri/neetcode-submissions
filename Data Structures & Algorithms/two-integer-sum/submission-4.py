class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        for i, val in enumerate(nums):
            if val in map:
                return [map[val], i]
            map[target - val] = i
        return
