class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tmap = {}
        window = {}

        for val in t:
            tmap[val] = 1 + tmap.get(val, 0)
        
        resl = -1
        resr = -1
        minlen = float('infinity')

        l = 0
        have = 0
        need = len(tmap)

        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c, 0)

            if c in tmap and tmap[c] == window[c]:
                have += 1

            while have == need:
                if (minlen > r - l + 1):
                    minlen = r - l + 1
                    resl = l
                    resr = r
                window[s[l]] -= 1
                if s[l] in tmap and window[s[l]] < tmap[s[l]]:
                    have -= 1
                l += 1
                print(tmap, window, minlen)
            print(tmap, window)
        return s[resl:resr+1] if minlen != float('infinity') else ""





        