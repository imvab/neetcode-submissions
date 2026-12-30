class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visited = [False] * n
        components = 0

        def dfs(e):
            if visited[e]:
                return False

            visited[e] = True
            for nei in adj[e]:
                dfs(nei)
            
            return True

        for i in range(n):
            if dfs(i):
                components += 1
        return components
            
