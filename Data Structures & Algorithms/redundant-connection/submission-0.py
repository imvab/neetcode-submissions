class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        adj = [[] for _ in range(n + 1)]

        def dfs(e, p):
            if visit[e]:
                return True

            visit[e] = True
            for nei in adj[e]:
                if nei == p:
                    continue
                if dfs(nei, e):
                    return True
            return False

        for u, v in edges:
            visit = [False] * (n + 1)
            adj[u].append(v)
            adj[v].append(u)

            if dfs(u, -1):
                return [u, v]
        return []