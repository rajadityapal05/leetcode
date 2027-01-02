
class Solution:
    def reverseParentheses(self, s: str) -> str:
        stack = []
        current = []

        for ch in s:
            if ch == '(':
                stack.append(current)
                current = []

            elif ch == ')':
                current.reverse()
                current = stack.pop() + current

            else:
                current.append(ch)

        return ''.join(current)
