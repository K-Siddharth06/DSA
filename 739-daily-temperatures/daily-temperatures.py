class Solution(object):
    def dailyTemperatures(self, temperatures):
        ans=[0]*len(temperatures)
        stack=[]
        for temp in range(len(temperatures)):
            while stack and temperatures[temp]>temperatures[stack[-1]]:
                popped=stack.pop()
                ans[popped]=temp-popped
            stack.append(temp)
        return ans