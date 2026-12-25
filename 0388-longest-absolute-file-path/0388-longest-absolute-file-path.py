
class Solution:
    def lengthLongestPath(self, input: str) -> int:
        lengths = [0] * (len(input) + 1)
        max_length = 0

        for line in input.split('\n'):
            depth = line.count('\t')
            name = line[depth:]

            current_length = lengths[depth] + len(name)

            if depth > 0:
                current_length += 1  # Add '/'

            if '.' in name:
                max_length = max(max_length, current_length)
            else:
                lengths[depth + 1] = current_length

        return max_length
