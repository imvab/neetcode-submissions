class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        s = []
        for a in asteroids:
            if s:
                if (s[-1] > 0 and a > 0) or s[-1] < 0 and a < 0:
                    s.append(a)
                    continue
                adda = False
                while (s and s[-1] > 0 and a < 0):
                    if s[-1] < abs(a):
                        s.pop()
                        adda = True
                    elif s[-1] > abs(a):
                        adda = False
                        break
                    else:
                        s.pop()
                        adda = False
                        break
                if (adda and a < 0) or a > 0:
                    s.append(a)      
            else:
                s.append(a)
        return s