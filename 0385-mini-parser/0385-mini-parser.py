
class Solution:
    def deserialize(self, s: str) -> NestedInteger:
        if s[0] != '[':
            return NestedInteger(int(s))

        stack = []
        i = 0

        while i < len(s):
            if s[i] == '[':
                stack.append(NestedInteger())

            elif s[i] == ']':
                nested = stack.pop()

                if stack:
                    stack[-1].add(nested)
                else:
                    return nested

            elif s[i] == ',':
                i += 1
                continue

            else:
                start = i

                while i < len(s) and (s[i].isdigit() or s[i] == '-'):
                    i += 1

                num = int(s[start:i])
                stack[-1].add(NestedInteger(num))
                continue

            i += 1
