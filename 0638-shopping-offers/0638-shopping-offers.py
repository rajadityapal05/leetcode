
from functools import lru_cache

class Solution:
    def shoppingOffers(self, price, special, needs):

        n = len(price)

        # Keep only offers that are cheaper than buying items separately
        offers = []

        for offer in special:
            cost = sum(offer[i] * price[i] for i in range(n))

            if cost > offer[n]:
                offers.append(offer)

        @lru_cache(None)
        def dfs(needs):

            # Buy all remaining items at normal prices
            total = sum(needs[i] * price[i] for i in range(n))

            # Try every special offer
            for offer in offers:

                new_needs = []
                valid = True

                for i in range(n):
                    if offer[i] > needs[i]:
                        valid = False
                        break

                    new_needs.append(needs[i] - offer[i])

                if valid:
                    total = min(
                        total,
                        offer[n] + dfs(tuple(new_needs))
                    )

            return total

        return dfs(tuple(needs))
