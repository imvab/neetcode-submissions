class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        s = []

        for token in tokens:
            if (token == '+' or token == '-' or token == '/' or token == '*'):
                b = int(s.pop())
                a = int(s.pop())
                if (token == '+'):
                    s.append(a+b)
                if (token == '-'):
                    s.append(a-b)
                if (token == '*'):
                    s.append(a*b)
                if (token == '/'):
                    s.append(a/b)
            else:
                s.append(token)
        return int(s.pop())
        