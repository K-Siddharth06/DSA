class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        allowed = {}
        for old, new in mappings:
            if old in allowed:
                allowed[old].add(new)
            else:
                allowed[old] = set([new])

        n, m = len(s), len(sub)
        empty = set()
        for i in range(n - m + 1):
            ok = True
            for j in range(m):
                a = sub[j]
                b = s[i + j]
                if a != b and b not in allowed.get(a, empty):
                    ok = False
                    break
            if ok:
                return True
        return False