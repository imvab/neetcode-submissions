class Solution:
    def simplifyPath(self, path: str) -> str:
        s = []
        path = path.split('/')

        for p in path:
            if p == ".":
                continue
            elif p == "":
                continue
            elif p == "..":
                if s:
                    s.pop()
            else:
                s.append(p)

        simple = '/'
        for x in s:
            simple += x + "/"

        return simple if simple == '/' else simple[:-1]