class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ds = {}
        dt = {}

        for val in list(s):
            if val in ds:
                ds[val] += 1
            else:
                ds[val] = 1
        for val in list(t):
            if val in dt:
                dt[val] += 1
            else:
                dt[val] = 1
        return ds == dt
        