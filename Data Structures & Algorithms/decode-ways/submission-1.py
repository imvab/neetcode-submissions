class Solution:
    def numDecodings(self, s: str) -> int:
        num = {len(s):1}

        for i in range(len(s) - 1, -1, -1):
            if s[i] == "0":
                num[i] = 0
            else:
                num[i] = num[i + 1]

            if ((i + 1 < len(s)) and (s[i] == '1' or (s[i] == '2' and s[i + 1] in "0123456") )):
                num[i] += num[i + 2]

        return num[0]