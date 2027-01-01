
class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        products.sort()

        result = []
        prefix = ""

        for ch in searchWord:
            prefix += ch

            left = 0
            right = len(products)

            # Find the first product >= prefix
            while left < right:
                mid = (left + right) // 2

                if products[mid] < prefix:
                    left = mid + 1
                else:
                    right = mid

            suggestions = []

            # Check the next three products
            for i in range(left, min(left + 3, len(products))):
                if products[i].startswith(prefix):
                    suggestions.append(products[i])
                else:
                    break

            result.append(suggestions)

        return result
