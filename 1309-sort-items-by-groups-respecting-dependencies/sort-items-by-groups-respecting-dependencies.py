class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        g = list(group)
        for i in range(n):
            if g[i] == -1:
                g[i] = m
                m += 1

        item_adj = [[] for _ in range(n)]
        item_deg = [0] * n
        grp_adj = [[] for _ in range(m)]
        grp_deg = [0] * m

        for i in range(n):
            gi = g[i]
            for b in beforeItems[i]:
                gb = g[b]
                if gb == gi:
                    item_adj[b].append(i)
                    item_deg[i] += 1
                else:
                    grp_adj[gb].append(gi)
                    grp_deg[gi] += 1

        def topo(nodes, adj, deg):
            q = [x for x in nodes if deg[x] == 0]
            head = 0
            while head < len(q):
                u = q[head]
                head += 1
                for v in adj[u]:
                    deg[v] -= 1
                    if deg[v] == 0:
                        q.append(v)
            if len(q) == len(nodes):
                return q
            return None

        grp_order = topo(list(range(m)), grp_adj, grp_deg)
        if grp_order is None:
            return []

        members = [[] for _ in range(m)]
        for i in range(n):
            members[g[i]].append(i)

        res = []
        for gr in grp_order:
            nodes = members[gr]
            if not nodes:
                continue
            order = topo(nodes, item_adj, item_deg)
            if order is None:
                return []
            res.extend(order)
        return res