class Solution(object):
    def calPoints(self, operations):
        stack=[]
        sum1=0
        for char in operations:
            if char=='+':
                stack.append(int(stack[-1])+int(stack[-2]))
            elif char=='D':
                stack.append(int(stack[-1])*2)
            elif char=='C':
                stack.pop()
            else:
                stack.append(char)
        for i in stack:
            sum1+=int(i)
        return int(sum1)
            