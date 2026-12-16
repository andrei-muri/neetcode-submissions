from typing import List

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return self.searchBin(nums, target, 0, len(nums) - 1)
    
    def searchBin(self, nums: List[int], target: int, left: int, right: int) -> int:
        if left > right:
            return -1
        
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        

        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                return self.searchBin(nums, target, left, mid - 1)
            else:
                return self.searchBin(nums, target, mid + 1, right)

        else:
            if nums[mid] < target <= nums[right]:
                return self.searchBin(nums, target, mid + 1, right)
            else:
                return self.searchBin(nums, target, left, mid - 1)