class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        pre = {i:[] for i in range(numCourses)}

        for crs, p in prerequisites:
            pre[crs].append(p)

        visited = set()

        def dfs(crs):
            if crs in visited:
                return False

            if pre[crs] == []:
                return True

            visited.add(crs)
            for p in pre[crs]:
                if not dfs(p):
                    return False
            visited.remove(crs)
            pre[crs] = []
            return True

        for c in range(numCourses):
            if not dfs(c):
                return False
        return True