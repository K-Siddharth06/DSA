class Solution(object):
    def calculate(self, s):
        total = 0
        sign = 1
        num = 0
        stack = []
        for ch in s:
            if '0' <= ch <= '9':
                num = num * 10 + ord(ch) - 48
            elif ch == '+' or ch == '-':
                total += sign * num
                num = 0
                sign = 1 if ch == '+' else -1
            elif ch == '(':
                stack.append(total)
                stack.append(sign)
                total = 0
                sign = 1
            elif ch == ')':
                total += sign * num
                num = 0
                total *= stack.pop()
                total += stack.pop()
        return total + sign * num