class Solution:
    def trap(self, height: List[int]) -> int:
        prefix_max = []
        suffix_max = [0] * len(height) 
        maximum = 0
        for h in height:
            if h > maximum:
                prefix_max.append(h)
                maximum = h
            else:
                prefix_max.append(maximum)
        
        maximum = 0
        for i in range(len(height) - 1, -1, -1):
            maximum = max(maximum, height[i])
            suffix_max[i] = maximum

        
        total_water = 0
        for i, h in enumerate(height):
            total_water += min(prefix_max[i], suffix_max[i]) - h

        return total_water