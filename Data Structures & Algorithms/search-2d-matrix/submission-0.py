class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0]) if m else 0
        left, right = 0, m * n - 1

        while left <= right:
            mid = left + (right - left) // 2
            i, j = divmod(mid, n)
            val = matrix[i][j]

            if val == target:
                return True
            elif val < target:
                left = mid + 1
            else:
                right = mid - 1

        return False