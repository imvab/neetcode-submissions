class Solution:
    def isValid(self, s: str) -> bool:
        st = []

        for i in range(len(s)):
            if (s[i] == '(' or s[i] == '[' or s[i] == '{'):
                st.append(s[i])

            if (len(st) == 0):
                return False
            if (s[i] == '}' and st.pop() != '{'):
                return False
            if (s[i] == ']' and st.pop() != '['):
                return False
            if (s[i] == ')' and st.pop() != '('):
                return False
        if (len(st) == 0):
            return True
        return False
        