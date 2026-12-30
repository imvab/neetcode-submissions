class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = 0
        for i in range(len(digits) - 1, -1, -1):
            s = digits[i] + carry
            if i == len(digits) - 1:
                s += 1

            carry = s // 10
            s = s % 10
            digits[i] = s
        if carry == 1:
            digits.insert(0, 1)
        return digits