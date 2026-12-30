class Solution:
    def compressedString(self, word: str) -> str:
        count = 1
        c = word[0]
        res = ""
        for i in range(1, len(word)):
            if word[i] == c:
                count += 1
            else:
                m = count // 9
                rem = count % 9

                if m > 0:
                    res = res + (m * ("9" + c))
                if rem > 0:
                    res = res + (str(rem) + c)
                c = word[i]
                count = 1
        m = count // 9
        rem = count % 9

        if m > 0:
            res = res + (m * ("9" + c))
        if rem > 0:
            res = res + (str(rem) + c)
        return res

        
