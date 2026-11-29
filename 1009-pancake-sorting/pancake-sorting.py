
class Solution:
    def pancakeSort(self, arr: List[int]) -> List[int]:
        result = []
        n = len(arr)

        for size in range(n, 1, -1):
            max_index = arr.index(size)

            # Already in its correct position.
            if max_index == size - 1:
                continue

            # Move the largest element to the front.
            if max_index != 0:
                arr[:max_index + 1] = arr[:max_index + 1][::-1]
                result.append(max_index + 1)

            # Move the largest element to its correct position.
            arr[:size] = arr[:size][::-1]
            result.append(size)

        return result
