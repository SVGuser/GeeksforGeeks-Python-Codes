class Solution:
    def findCheapestCost(self, V: int, edges: list[list[int]], src: int, dst: int, k: int) -> int:
        distance = [float('inf')] * V
        distance[src] = 0
        for _ in range(k + 1):
            temp = list(distance)
            for b, m, w in edges:
                if distance[b] != float('inf') and distance[b] + w < temp[m]:
                    temp[m] = distance[b] + w
            distance = temp
        return -1 if distance[dst] == float('inf') else distance[dst]
