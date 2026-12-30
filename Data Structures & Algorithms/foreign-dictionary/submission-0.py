class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {c:set() for w in words for c in w}

        for i in range(len(words) - 1):
            w1 = words[i]
            w2 = words[i + 1]

            minLen = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""

            for j in range(minLen):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break

        visited = {} # True = part of curr cycle, False = visited but not part of cycle, Not present = Not visited
        res = []

        def dfs(e):
            if e in visited:
                return visited[e]

            visited[e] = True

            for nei in adj[e]:
                if dfs(nei):
                    return True
            visited[e] = False
            res.append(e)

        for e in adj:
            if dfs(e):
                return ""
        res.reverse()
        return "".join(res)

