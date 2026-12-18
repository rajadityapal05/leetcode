
class Solution:
    def findReplaceString(self, s, indices, sources, targets):
        operations = {}

        for i in range(len(indices)):
            operations.setdefault(indices[i], []).append((sources[i], targets[i]))

        result = []
        i = 0

        while i < len(s):
            if i in operations:
                for source, target in operations[i]:
                    if s[i:i + len(source)] == source:
                        result.append(target)
                        i += len(source)
                        break
                else:
                    result.append(s[i])
                    i += 1
            else:
                result.append(s[i])
                i += 1

        return ''.join(result)
