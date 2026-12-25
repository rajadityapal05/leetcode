
from collections import deque

class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        if startGene == endGene:
            return 0

        bank = set(bank)

        if endGene not in bank:
            return -1

        queue = deque([(startGene, 0)])
        visited = {startGene}
        genes = ['A', 'C', 'G', 'T']

        while queue:
            gene, steps = queue.popleft()

            for i in range(8):
                for char in genes:
                    if gene[i] == char:
                        continue

                    new_gene = gene[:i] + char + gene[i + 1:]

                    if new_gene in bank and new_gene not in visited:
                        if new_gene == endGene:
                            return steps + 1

                        visited.add(new_gene)
                        queue.append((new_gene, steps + 1))

        return -1
