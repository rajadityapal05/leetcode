from collections import deque

class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        n = len(senate)

        radiant = deque()
        dire = deque()

        # Store the positions of senators
        for i in range(n):
            if senate[i] == 'R':
                radiant.append(i)
            else:
                dire.append(i)

        # Continue until one party is eliminated
        while radiant and dire:
            r = radiant.popleft()
            d = dire.popleft()

            # Senator with smaller index acts first
            if r < d:
                radiant.append(r + n)
            else:
                dire.append(d + n)

        if radiant:
            return "Radiant"
        else:
            return "Dire"