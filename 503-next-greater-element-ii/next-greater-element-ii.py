class Solution(object):
    def nextGreaterElements(self, nums):
        ans=[-1]*len(nums)
        stack=[]
        for i in range(2*len(nums)):
            cur=nums[i%len(nums)]
            while stack and nums[stack[-1]]<cur:
                ans[stack.pop()]=cur
            if i<len(nums):
                stack.append(i)
        return ans


        