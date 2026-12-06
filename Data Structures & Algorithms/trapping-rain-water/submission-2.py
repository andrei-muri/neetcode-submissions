class Solution:
    def trap(self, height: List[int]) -> int:
        prefix_max = []
        suffix_max = []
        maximum = 0
        for h in height:
            if h > maximum:
                prefix_max.append(h)
                maximum = h
            else:
                prefix_max.append(maximum)
        
        maximum = 0
        for h in reversed(height):
            maximum = max(maximum, h)
            suffix_max.append(maximum)
        suffix_max.reverse()
        
        total_water = 0
        for i, h in enumerate(height):
            total_water += min(prefix_max[i], suffix_max[i]) - h

        return total_water