class Solution:
    def resultingString(self, s: str) -> str:
        stack = ['']

        for ch in s:
            if stack[-1] and (abs(ord(stack[-1]) - ord(ch)) == 1 or abs(ord(stack[-1]) - ord(ch)) == 25):
                stack.pop()
            else:
                stack.append(ch)
        
        return ''.join(stack)