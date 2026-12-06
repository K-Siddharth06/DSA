from collections import defaultdict

class Solution(object):
    def validArrangement(self, pairs):
        g = defaultdict(list)
        out = defaultdict(int)
        for u, v in pairs:
            g[u].append(v)
            out[u] += 1
            out[v] -= 1
        start = pairs[0][0]
        for u, d in out.items():
            if d == 1:
                start = u
                break
        stack = [start]
        res = []
        while stack:
            u = stack[-1]
            if g[u]:
                stack.append(g[u].pop())
            else:
                v = stack.pop()
                if stack:
                    res.append([stack[-1], v])
        res.reverse()
        return res