class Solution:
    def resultingString(self, s):
        def is_consecutive(c1, c2):
            d = abs(ord(c1) - ord(c2))
            return d == 1 or d == 25
        
        stack = []
        for c in s:
            if stack and is_consecutive(stack[-1], c):
                stack.pop()
            else:
                stack.append(c)
        return ''.join(stack)




        
        