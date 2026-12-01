class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x

        ab = a * b // gcd(a, b)
        ac = a * c // gcd(a, c)
        bc = b * c // gcd(b, c)
        abc = ab * c // gcd(ab, c)
        lo, hi = 1, n * min(a, b, c)
        while lo < hi:
            mid = (lo + hi) // 2
            cnt = (mid // a + mid // b + mid // c
                   - mid // ab - mid // ac - mid // bc
                   + mid // abc)
            if cnt >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo