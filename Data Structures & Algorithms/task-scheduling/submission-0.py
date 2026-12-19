from collections import Counter

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        task_n = len(tasks)
        counts = Counter(tasks)
        top = max(counts.values())
        tied = sum(1 for c in counts.values() if c == top)

        def cycles(top, tied):
            n_gaps = top - 1
            width = n + 1

            return n_gaps * width + tied

        return max(task_n, cycles(top, tied))