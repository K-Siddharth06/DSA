class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        parent = range(n)

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        ans = []

        for u, v in requests:
            pu = find(u)
            pv = find(v)

            if pu == pv:
                ans.append(True)
                continue

            valid = True

            for x, y in restrictions:
                px = find(x)
                py = find(y)

                if (px == pu and py == pv) or (px == pv and py == pu):
                    valid = False
                    break

            if valid:
                parent[pu] = pv

            ans.append(valid)

        return ans