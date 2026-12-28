class Solution(object):
    def evalRPN(self, tokens):
        stack = []
        for ch in tokens:
            if ch == '+' or ch == '-' or ch == '*' or ch == '/':
                temp = []
                temp.append(stack.pop())
                temp.append(stack.pop())
                a = temp.pop()
                b = temp.pop()
                if ch == '+':
                    stack.append(a + b)
                elif ch == '-':
                    stack.append(a - b)
                elif ch == '*':
                    stack.append(a * b)
                else:
                    q = abs(a) // abs(b)
                    if (a < 0) != (b < 0):
                        q = -q
                    stack.append(q)
            else:
                stack.append(int(ch))
        return stack[0]