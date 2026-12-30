class Solution:
    def backtrack(result, n, s, left, right):
        if (len(s) == 2 * n):
            result.append(s)
            return
        
        if (left < n):
            Solution.backtrack(result, n, s + '(', left + 1, right)
        if (right < left):
            Solution.backtrack(result, n, s + ')', left, right + 1)


    def generateParenthesis(self, n: int) -> List[str]:
        result = []

        Solution.backtrack(result, n, "", 0, 0)
        return result