class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        moves = [[] for _ in range(n + 1)]
        rev_adj = [[] for _ in range(n + 1)]
        for p, q in gates:
            moves[p].append(q)
            rev_adj[q].append(p)
        vis = [False] * (n + 1)
        deg = []
        for go in range(1, n + 1):
            if vis[go]:
                continue
            vis[go] = True
            stack = [(go, 0)]
            while stack:
                node, idx = stack[-1]
                if idx < len(moves[node]):
                    stack[-1] = (node, idx + 1)
                    nxt = moves[node][idx]
                    if not vis[nxt]:
                        vis[nxt] = True
                        stack.append((nxt, 0))
                else:
                    deg.append(node)
                    stack.pop()
        comp = [-1] * (n + 1)
        comp_size = []
        scc = 0
        for go in reversed(deg):
            if comp[go] != -1:
                continue
            comp[go] = scc
            length = 0
            stack = [go]
            while stack:
                node = stack.pop()
                length += 1
                for nxt in rev_adj[node]:
                    if comp[nxt] == -1:
                        comp[nxt] = scc
                        stack.append(nxt)
            comp_size.append(length)
            scc += 1
        scc_deg = [0] * scc
        for p, q in gates:
            u, v = comp[p], comp[q]
            if u != v:
                scc_deg[u] += 1
        remain_scc = [i for i in range(scc) if scc_deg[i] == 0]
        if len(remain_scc) == 1:
            return comp_size[remain_scc[0]]
        return 0
