from collections import defaultdict
import re
from typing import List

class Solution:
    def basicCalculatorIV(self, expression: str, evalvars: List[str], evalints: List[int]) -> List[str]:
        values = dict(zip(evalvars, evalints))

        def add(a, b, sign=1):
            result = defaultdict(int)

            for term, coeff in a.items():
                result[term] += coeff

            for term, coeff in b.items():
                result[term] += sign * coeff

            return {term: coeff for term, coeff in result.items() if coeff != 0}

        def multiply(a, b):
            result = defaultdict(int)

            for term1, coeff1 in a.items():
                for term2, coeff2 in b.items():
                    term = tuple(sorted(term1 + term2))
                    result[term] += coeff1 * coeff2

            return {term: coeff for term, coeff in result.items() if coeff != 0}

        tokens = re.findall(r'[a-z]+|\d+|[()+\-*]', expression)
        index = 0

        def factor():
            nonlocal index
            token = tokens[index]
            index += 1

            if token == '(':
                result = expr()
                index += 1
                return result

            if token.isdigit():
                return {(): int(token)}

            if token in values:
                return {(): values[token]}

            return {(token,): 1}

        def term():
            nonlocal index
            result = factor()

            while index < len(tokens) and tokens[index] == '*':
                index += 1
                result = multiply(result, factor())

            return result

        def expr():
            nonlocal index
            result = term()

            while index < len(tokens) and tokens[index] in ('+', '-'):
                op = tokens[index]
                index += 1
                next_term = term()

                if op == '+':
                    result = add(result, next_term)
                else:
                    result = add(result, next_term, -1)

            return result

        poly = expr()

        # Remove zero-coefficient terms
        poly = {term: coeff for term, coeff in poly.items() if coeff != 0}

        # Sort by descending degree, then lexicographically
        terms = sorted(poly.keys(), key=lambda x: (-len(x), x))

        answer = []

        for term in terms:
            coeff = poly[term]

            if term:
                answer.append(str(coeff) + '*' + '*'.join(term))
            else:
                answer.append(str(coeff))

        return answer