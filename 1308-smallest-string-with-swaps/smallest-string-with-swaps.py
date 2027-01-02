
from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:

        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        # Find the parent of a node
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        # Join two groups
        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a == root_b:
                return

            if rank[root_a] < rank[root_b]:
                root_a, root_b = root_b, root_a

            parent[root_b] = root_a

            if rank[root_a] == rank[root_b]:
                rank[root_a] += 1

        # Connect all swappable indices
        for a, b in pairs:
            union(a, b)

        # Group characters by connected component
        groups = defaultdict(list)

        for i in range(n):
            root = find(i)
            groups[root].append(s[i])

        # Sort characters in every group
        for chars in groups.values():
            chars.sort(reverse=True)

        # Build the smallest string
        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return ''.join(result)
