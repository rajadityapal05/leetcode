
class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        stack = []
        remove = set()

        # Find unmatched parentheses
        for i, ch in enumerate(s):

            if ch == '(':
                stack.append(i)

            elif ch == ')':
                if stack:
                    stack.pop()
                else:
                    remove.add(i)

        # Remaining opening parentheses are unmatched
        for i in stack:
            remove.add(i)

        # Build the final valid string
        result = []

        for i, ch in enumerate(s):
            if i not in remove:
                result.append(ch)

        return ''.join(result)
