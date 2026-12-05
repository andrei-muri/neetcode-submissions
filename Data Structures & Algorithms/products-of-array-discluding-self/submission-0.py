class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        has_zero = False
        product = 1
        for i, num in enumerate(nums):
            if num != 0:
                product = product * num
            elif has_zero:
                return [0] * len(nums)
            else: 
                has_zero = True
                pos = i
        prods = [0] * len(nums)
        if has_zero:
                prods[pos] = product
                return prods
        for i, num in enumerate(nums):
            prods[i] = int(product / num)
        
        return prods