class Solution:
    def decodeString(self, s: str) -> str:
        stack = []

        i = len(s) - 1
        while (i >= 0):
            c = s[i]
            if (c.isalpha()) or c == ']':
                stack.append(c)
            elif c == '[':
                temp = ''
                while stack and stack[-1].isalpha():
                    temp += stack.pop()
                stack.pop()
                stack.append(temp)
            else:
                if i - 1 >= 0 and s[i - 1].isnumeric():
                    c = s[i - 1] + c
                    i -= 1
                if i - 1 >= 0 and s[i - 1].isnumeric():
                    c = s[i - 1] + c
                    i -= 1
                print(c)
                stack.append(stack.pop() * int(c))
            print(stack)
            i -= 1
        
        res = ""
        while stack:
            res += stack.pop()
        return res




        