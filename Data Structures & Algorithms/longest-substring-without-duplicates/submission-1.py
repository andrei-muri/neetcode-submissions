class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = 0
        maximum = 0
        for i in range(len(s)):
            if s[i] in seen:
                while s[i] != s[left]:
                    seen.remove(s[left])
                    left += 1
                seen.remove(s[left])
                left += 1

            seen.add(s[i])
            maximum = max(maximum, i - left + 1)
        
        return maximum
