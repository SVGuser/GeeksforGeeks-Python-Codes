from collections import deque
class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        V = len(adj)
        if V <= 2:
            return list(range(V))
        degree = [len(child) for child in adj]
        leave = deque([i for i in range(V) if degree[i] == 1])
        remain = V
        while remain > 2:
            count_leave = len(leave)
            remain -= count_leave
            for _ in range(count_leave):
                leaf = leave.popleft()
                for child in adj[leaf]:
                    degree[child] -= 1
                    if degree[child] == 1:
                        leave.append(child)
        return list(leave)
