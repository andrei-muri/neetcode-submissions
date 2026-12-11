class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return self.bin_search(nums, 0, len(nums) - 1, target)

    def bin_search(self, nums: List[int], left: int, right: int, target: int) -> int:
        if left == right and nums[left] == target:
            return left
        if left == right:
            return -1
        mid = left + (right - left) // 2
        res_left = self.bin_search(nums, left, mid, target)
        res_right = self.bin_search(nums, mid + 1, right, target)
        if res_left != -1:
            return res_left
        elif res_right != -1:
            return res_right
        else:
            return -1