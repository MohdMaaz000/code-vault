class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        result = []

        def backtrack(start, path, total):
            if total == target:
                result.append(path[:])
                return

            if total > target:
                return

            for i in range(start, len(candidates)):

                # Skip duplicate elements at the same recursion level
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                # No need to continue if the sum exceeds target
                if total + candidates[i] > target:
                    break

                path.append(candidates[i])

                # Move to i + 1 because each number can be used only once
                backtrack(i + 1, path, total + candidates[i])

                path.pop()

        backtrack(0, [], 0)

        return result