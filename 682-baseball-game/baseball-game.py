class Solution(object):
    def calPoints(self, operations):
        stack=[]
        sum1=0
        for ch in operations:
            if ch=='+':
                stack.append(int(stack[-1])+int(stack[-2]))
            elif ch=='D':
                stack.append(int(stack[-1])*2)
            elif ch=='C':
                stack.pop()
            else:
                stack.append(ch)
        for i in stack:
            sum1+=int(i)
        return sum1