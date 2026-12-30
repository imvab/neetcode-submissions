class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        g = {}
        for word in words:
            for c in word:
                g[c] = set()

        for i in range(len(words) - 1):
            word1 = words[i]
            word2 = words[i + 1]

            minLen = min(len(word1), len(word2))
            if (len(word1) > len(word2) and word1[:minLen] == word2[:minLen]):
                return ""

            for j in range(minLen):
                if word1[j] == word2[j]:
                    continue
                g[word1[j]].add(word2[j])
                break

        visited = {}
        res = []
        def dfs(e):
            if e in visited:
                return visited[e]
            visited[e] = True

            for n in g[e]:
                if dfs(n):
                    return True
            visited[e] = False
            res.append(e)
    
        for e in g:
            if dfs(e):
                return ""

        res.reverse()


        return "".join(res)
        