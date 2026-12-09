class Solution:
    def isValid(self, s: str) -> bool:
        inverse = {')': '(', '}': '{', ']': '['}
        stack = []

        for p in s:
            if p not in inverse:
                stack.append(p)
            elif not stack or stack.pop() != inverse[p]:
                return False

        return not stack