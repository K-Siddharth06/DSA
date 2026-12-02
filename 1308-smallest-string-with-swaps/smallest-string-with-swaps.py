class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        groups = {}
        for i in range(n):
            r = find(i)
            if r in groups:
                groups[r].append(i)
            else:
                groups[r] = [i]

        res = [''] * n
        for idxs in groups.values():
            if len(idxs) == 1:
                res[idxs[0]] = s[idxs[0]]
                continue
            chars = sorted(s[i] for i in idxs)
            for i, ch in zip(idxs, chars):
                res[i] = ch
        return ''.join(res)