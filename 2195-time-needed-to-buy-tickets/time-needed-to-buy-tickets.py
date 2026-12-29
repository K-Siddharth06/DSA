class Solution(object):
    def timeRequiredToBuy(self, tickets, k):
        need = tickets[k]
        res = 0
        i = 0
        n = len(tickets)
        while i < n:
            t = tickets[i]
            if i <= k:
                res += t if t < need else need
            else:
                res += t if t < need - 1 else need - 1
            i += 1
        return res