class Solution(object):
    def evalRPN(self, tokens):
        stack = []
        for ch in tokens:
            if ch == '+' or ch == '-' or ch == '*' or ch == '/':
                b = stack.pop()
                if ch == '+':
                    stack[-1] += b
                elif ch == '-':
                    stack[-1] -= b
                elif ch == '*':
                    stack[-1] *= b
                else:
                    stack[-1] = int(stack[-1] / float(b))
            else:
                stack.append(int(ch))
        return stack[0]