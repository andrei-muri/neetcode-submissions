class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []  # Stores (start_index, height)
        max_area = 0

        for i, h in enumerate(heights):
            start = i
            while stack and h < stack[-1][1]:
                prev_i, prev_h = stack.pop()
                max_area = max(max_area, prev_h * (i - prev_i))
                start = prev_i  # Extend current bar's left boundary backward
            stack.append((start, h))

        # Flush remaining bars that extend all the way to the right end
        n = len(heights)
        for prev_i, prev_h in stack:
            max_area = max(max_area, prev_h * (n - prev_i))

        return max_area