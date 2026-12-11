class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #monotonic decreasing stack approach. keep a stack of decreasing elements. at each step, if the element is smaller than the top of the stack, add it on the stack with its index. if element is greater, than that means that this greater element is the first greater elements for some elements from the stack. pop the stack and compute the difference till the element is not greater than the top of the stack
        length = len(temperatures)
        if length == 0:
            return []
        result = [0] * length
        stack = [(temperatures[0], 0)]
        for i in range(1, length):
            top, top_index = stack[-1]
            while top < temperatures[i]:
                    result[top_index] = i - top_index
                    stack.pop()
                    if len(stack) == 0:
                        break
                    top, top_index = stack[-1]
            stack.append((temperatures[i], i))
        
        return result
                 
