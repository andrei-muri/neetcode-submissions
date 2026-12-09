from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        need = Counter(t)
        window = {}
        have, required = 0, len(need)

        res_left, res_right = -1, -1
        shortest_len = float("inf")
        left = 0

        for right, char in enumerate(s):
            # 1. Expand window to the right
            window[char] = window.get(char, 0) + 1
            if char in need and window[char] == need[char]:
                have += 1

            # 2. Shrink from the left while all character counts are satisfied
            while have == required:
                if (right - left + 1) < shortest_len:
                    shortest_len = right - left + 1
                    res_left, res_right = left, right

                left_char = s[left]
                window[left_char] -= 1
                if left_char in need and window[left_char] < need[left_char]:
                    have -= 1
                left += 1

        return s[res_left:res_right + 1] if shortest_len != float("inf") else ""