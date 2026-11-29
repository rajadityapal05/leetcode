
class Solution:
    def sumEvenAfterQueries(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        even_sum = sum(num for num in nums if num % 2 == 0)
        answer = []

        for val, index in queries:
            # Remove the old value if it is even.
            if nums[index] % 2 == 0:
                even_sum -= nums[index]

            # Apply the query.
            nums[index] += val

            # Add the updated value if it is even.
            if nums[index] % 2 == 0:
                even_sum += nums[index]

            answer.append(even_sum)

        return answer
