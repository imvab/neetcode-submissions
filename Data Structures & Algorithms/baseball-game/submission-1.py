class Solution:
    def calPoints(self, operations: List[str]) -> int:
        s = []

        for op in operations:
            if op == '+':
                x = s.pop()
                y = s.pop()
                s.append(y)
                s.append(x)
                s.append(x + y)
            elif op == 'C':
                s.pop()
            elif op == 'D':
                s.append(s[-1] * 2)
            else:
                s.append(int(op))
            print(s)
        
        return sum(s)