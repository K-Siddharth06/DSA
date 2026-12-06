class Solution(object):
    def sumSubarrayMins(self, arr):
        n = len(arr)
        stack = []
        total = 0
        for i in range(n + 1):
            cur = arr[i] if i < n else 0
            while stack and arr[stack[-1]] >= cur:
                j = stack.pop()
                left = stack[-1] if stack else -1
                total += arr[j] * (j - left) * (i - j)
            stack.append(i)
        return total % (10**9 + 7)