class Solution:
    def findMin(self, nums: List[int]) -> int:
        return self.findMinBin(nums, 0, len(nums) - 1)
    
    def findMinBin(self, nums: List[int], left: int, right: int) -> int:
        if left == right:
            return nums[left]
        
        mid = left + (right - left) // 2
        if nums[left] <= nums[mid] and nums[mid] <= nums[right]:
            return nums[left]
        elif nums[mid] < nums[left]:
            return self.findMinBin(nums, left, mid)
        else:
            return self.findMinBin(nums, mid + 1, right)
        