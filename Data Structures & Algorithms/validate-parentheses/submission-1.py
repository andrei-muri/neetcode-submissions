class Solution:
    def isValid(self, s: str) -> bool:
        inverse = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        
        stack = []

        for p in s:
            if self.is_open(p):
                stack.append(p)
            elif len(stack) != 0:
                top = stack.pop()
                if top != inverse[p]:
                    return False
            else:
                return False
        
        return len(stack) == 0
    
    def is_open(self, p):
        return p in ['(', '[', '{']