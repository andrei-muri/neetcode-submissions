import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        nums_i = [(num, i) for i, num in enumerate(nums)]

        heap = nums_i[:(k-1)]
        heapq.heapify_max(heap)
        left = 0
        maxs = []
        for num, right in nums_i[k-1:]:
            heapq.heappush_max(heap, (num, right))
            mx, i = 0, 0
            while True:
                mx, i = heap[0]
                if i >= left and i <= right:
                    break
                _ , _ = heapq.heappop_max(heap)
            maxs.append(mx)
            left += 1
        
        return maxs