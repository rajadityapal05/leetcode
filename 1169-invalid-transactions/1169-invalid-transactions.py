
class Solution:
    def invalidTransactions(self, transactions):
        n = len(transactions)
        arr = []
        invalid = [False] * n

        for t in transactions:
            name, time, amount, city = t.split(",")
            arr.append((name, int(time), int(amount), city))

        for i in range(n):
            name1, time1, amount1, city1 = arr[i]

            if amount1 > 1000:
                invalid[i] = True

            for j in range(i + 1, n):
                name2, time2, amount2, city2 = arr[j]

                if name1 == name2 and city1 != city2 and abs(time1 - time2) <= 60:
                    invalid[i] = True
                    invalid[j] = True

        return [transactions[i] for i in range(n) if invalid[i]]
