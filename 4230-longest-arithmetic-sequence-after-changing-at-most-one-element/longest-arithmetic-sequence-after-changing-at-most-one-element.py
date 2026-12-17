class Solution(object):
    def longestArithmetic(self, nums):
        n = len(nums)
        L = [1] * n
        R = [1] * n
        L[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                L[i] = L[i - 1] + 1
            else:
                L[i] = 2
        R[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                R[i] = R[i + 1] + 1
            else:
                R[i] = 2
        ans = 2
        for i in range(n - 1):
            if L[i] + 1 > ans:
                ans = L[i] + 1
        for i in range(1, n):
            if R[i] + 1 > ans:
                ans = R[i] + 1
        for i in range(1, n - 1):
            s = nums[i - 1] + nums[i + 1]
            if s % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2
                left = 1
                if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                    left = L[i - 1]
                right = 1
                if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                    right = R[i + 1]
                if left + right + 1 > ans:
                    ans = left + right + 1
        return ans