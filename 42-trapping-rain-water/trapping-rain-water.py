class Solution(object):
    def trap(self, height):
        l, r = 0, len(height) - 1
        lm = rm = res = 0
        while l < r:
            if height[l] < height[r]:
                lm = max(lm, height[l])
                res += lm - height[l]
                l += 1
            else:
                rm = max(rm, height[r])
                res += rm - height[r]
                r -= 1
        return res