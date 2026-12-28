class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        cover = [0] * (n + 1)
        for i in range(n):
            v = lights[i]
            if v > 0:
                lo = i - v
                if lo < 0:
                    lo = 0
                hi = i + v
                if hi > n - 1:
                    hi = n - 1
                cover[lo] += 1
                cover[hi + 1] -= 1
        res = 0
        cur = 0
        i = 0
        while i < n:
            cur += cover[i]
            if cur > 0:
                i += 1
            else:
                res += 1
                j = i + 1
                while j < n and j <= i + 2:
                    cur += cover[j]
                    j += 1
                i = j
        return res