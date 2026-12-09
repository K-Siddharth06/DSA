class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        allowed = {}
        for old, new in mappings:
            if old in allowed:
                allowed[old].add(new)
            else:
                allowed[old] = set([new])

        pos = {}
        for j, ch in enumerate(sub):
            pos[ch] = pos.get(ch, 0) | (1 << j)

        mask = {}
        for ch, p in pos.items():
            mask[ch] = mask.get(ch, 0) | p
            if ch in allowed:
                for b in allowed[ch]:
                    mask[b] = mask.get(b, 0) | p

        goal = 1 << (len(sub) - 1)
        d = 0
        for c in s:
            d = ((d << 1) | 1) & mask.get(c, 0)
            if d & goal:
                return True
        return False