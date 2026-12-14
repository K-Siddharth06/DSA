class Solution(object):
    def countPyramids(self, grid):
        m = len(grid)
        n = len(grid[0])

        def count(order):
            prev = [0] * n
            total = 0
            for r in order:
                row = grid[r]
                cur = [0] * n
                for c in range(n):
                    if row[c]:
                        if c == 0 or c == n - 1:
                            cur[c] = 1
                        else:
                            a = prev[c - 1]
                            b = prev[c]
                            d = prev[c + 1]
                            if b < a:
                                a = b
                            if d < a:
                                a = d
                            cur[c] = a + 1
                            total += a
                prev = cur
            return total

        return count(range(m - 1, -1, -1)) + count(range(m))