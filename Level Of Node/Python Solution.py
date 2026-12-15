from collections import deque
class Solution:
  def nodeLevel(self, adj: list[list[int]], x: int) -> int:
    V = len(adj)
    if x < 0 or x >= V:
      return -1
    vis = [False] * V
    q = deque([(0. 0)])
    vis[0] = True
    while q:
      curr, lvl = q.popleft()
      if curr == x:
        return lvl
      for child in adj[curr]:
        if not vis[child]:
          vis[child] = True
          q.append((child, lvl + 1))
    return -1
